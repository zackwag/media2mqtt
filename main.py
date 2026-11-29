"""media2mqtt: publishes macOS media app state to Home Assistant via MQTT.

Env vars:
  MQTT_HOST                 required
  MQTT_PORT                 optional, default 1883
  MQTT_USERNAME             optional
  MQTT_PASSWORD             optional
  MQTT_TLS                  optional, default false; implied by the three below
  MQTT_CA_CERT              optional, CA certificate (PEM) for a private CA
  MQTT_CLIENT_CERT          optional, client certificate (PEM); needs MQTT_CLIENT_KEY
  MQTT_CLIENT_KEY           optional, client certificate's private key (PEM)
  MQTT_DISCOVERY_PREFIX     optional, default "homeassistant"
  MQTT_TOPIC_PREFIX         optional, default "media2mqtt"
  DEVICE_NAME               optional, default is the Mac's hostname. Display-only:
                            entities and topics are keyed on a hash of the Mac's
                            hardware UUID (logged at startup as the device ID).
  ENABLED_APPS             optional, comma-separated, default "music"
                            choices: music, podcasts
  POLL_INTERVAL_SECONDS     optional, default 1

Playback control:
  nowplaying-cli is required (`brew install nowplaying-cli`); media2mqtt exits
  at startup if it can't be found. media2mqtt subscribes to a command topic
  (MQTT_TOPIC_PREFIX/{device_id}/command) and runs
  play/pause/togglePlayPause/next/previous against it. nowplaying-cli controls
  playback at the system level, so this works regardless of which app is
  playing.

  media2mqtt also publishes MQTT discovery for a real `media_player` entity (title/artist/transport controls) via the
  "MQTT Media Player" HACS integration: https://github.com/bkbilly/mqtt_media_player
  Core Home Assistant has no native MQTT discovery schema for media_player, so
  this requires that third-party integration to be installed, and only works
  when MQTT_DISCOVERY_PREFIX is left at its default "homeassistant".

Last.fm scrobbling:
  LASTFM_SESSION_KEY        required to enable scrobbling (see lastfm_auth.py)
  LASTFM_API_KEY            optional, defaults to media2mqtt's shared app key
  LASTFM_API_SECRET         optional, defaults to media2mqtt's shared app secret

  If LASTFM_SESSION_KEY is set, media2mqtt sends a now-playing update and
  scrobble to Last.fm for the active track, per-app: only apps whose adapter
  sets `scrobble = True` in media_apps.py participate (Music does; Podcasts
  doesn't, since Last.fm scrobbles are for music tracks, not episodes).
"""

from __future__ import annotations

import logging
import os
import platform
import sys
import time

from media_apps import AVAILABLE_APPS, MediaState, find_nowplaying_cli, get_artwork_b64
from mqtt_publisher import MqttPublisher, get_device_id
from playback_control import PlaybackController, get_muted, get_volume
from scrobbler import DEFAULT_API_KEY, DEFAULT_API_SECRET, LastfmScrobbler, ScrobbleTracker

_TITLE_KEYS = {"music": "track", "podcasts": "episode"}
_MEDIA_TYPES = {"music": "music", "podcasts": "podcast"}

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
_LOGGER = logging.getLogger("media2mqtt")


_TLS_TRUE = ("true", "1", "yes")
_TLS_FALSE = ("false", "0", "no")


def _mqtt_tls_from_env(environ) -> dict | None:
    """Return paho tls_set() kwargs from the MQTT_TLS / MQTT_*_CERT / MQTT_CLIENT_KEY
    env vars, or None for plain TCP. Raises ValueError on a conflicting combination."""
    raw = environ.get("MQTT_TLS", "").strip().lower()
    if raw and raw not in _TLS_TRUE + _TLS_FALSE:
        raise ValueError(f"MQTT_TLS must be true or false, got {environ['MQTT_TLS']!r}")
    files = {
        name: environ.get(name) or None
        for name in ("MQTT_CA_CERT", "MQTT_CLIENT_CERT", "MQTT_CLIENT_KEY")
    }
    set_files = [name for name, path in files.items() if path]
    if raw in _TLS_FALSE and set_files:
        raise ValueError(f"MQTT_TLS is false but {', '.join(set_files)} is set")
    if bool(files["MQTT_CLIENT_CERT"]) != bool(files["MQTT_CLIENT_KEY"]):
        raise ValueError("MQTT_CLIENT_CERT and MQTT_CLIENT_KEY must be set together")
    if raw not in _TLS_TRUE and not set_files:
        return None
    return {
        "ca_certs": files["MQTT_CA_CERT"],
        "certfile": files["MQTT_CLIENT_CERT"],
        "keyfile": files["MQTT_CLIENT_KEY"],
    }


def _require_env(name: str) -> str:
    value = os.environ.get(name)
    if not value:
        _LOGGER.error("Missing required environment variable: %s", name)
        sys.exit(1)
    return value


def _parse_float(value: str | None) -> float | None:
    if not value:
        return None
    try:
        return float(value)
    except ValueError:
        return None


def main() -> None:
    mqtt_host = _require_env("MQTT_HOST")
    mqtt_port = int(os.environ.get("MQTT_PORT") or "1883")
    mqtt_username = os.environ.get("MQTT_USERNAME")
    mqtt_password = os.environ.get("MQTT_PASSWORD")
    discovery_prefix = os.environ.get("MQTT_DISCOVERY_PREFIX", "homeassistant")
    topic_prefix = os.environ.get("MQTT_TOPIC_PREFIX", "media2mqtt")
    device_name = os.environ.get("DEVICE_NAME", platform.node())
    enabled_app_keys = [
        k.strip().lower() for k in os.environ.get("ENABLED_APPS", "music").split(",")
    ]
    poll_interval = int(os.environ.get("POLL_INTERVAL_SECONDS", "1"))
    try:
        mqtt_tls = _mqtt_tls_from_env(os.environ)
    except ValueError as exc:
        _LOGGER.error("Invalid MQTT TLS config: %s", exc)
        sys.exit(1)

    nowplaying_bin = find_nowplaying_cli()
    if not nowplaying_bin:
        _LOGGER.error("nowplaying-cli is required: brew install nowplaying-cli")
        sys.exit(1)

    apps = []
    for key in enabled_app_keys:
        cls = AVAILABLE_APPS.get(key)
        if cls is None:
            _LOGGER.error("Unknown app %r. Available: %s", key, ", ".join(AVAILABLE_APPS))
            sys.exit(1)
        apps.append((key, cls()))

    scrobble_tracker: ScrobbleTracker | None = None
    scrobble_app_keys: set[str] = set()
    lastfm_session_key = os.environ.get("LASTFM_SESSION_KEY")
    if lastfm_session_key:
        lastfm_api_key = os.environ.get("LASTFM_API_KEY", DEFAULT_API_KEY)
        lastfm_api_secret = os.environ.get("LASTFM_API_SECRET", DEFAULT_API_SECRET)
        scrobbler = LastfmScrobbler(lastfm_api_key, lastfm_api_secret, lastfm_session_key)
        scrobble_tracker = ScrobbleTracker(scrobbler)
        scrobble_app_keys = {key for key, app in apps if app.scrobble}
        _LOGGER.info(
            "Last.fm scrobbling enabled for: %s", ", ".join(scrobble_app_keys) or "(no apps)"
        )

    try:
        device_id = get_device_id()
    except RuntimeError as exc:
        _LOGGER.error("Cannot determine a stable device ID: %s", exc)
        sys.exit(1)
    _LOGGER.info("Device ID: %s (%s)", device_id, device_name)

    publisher = MqttPublisher(
        host=mqtt_host,
        port=mqtt_port,
        username=mqtt_username,
        password=mqtt_password,
        discovery_prefix=discovery_prefix,
        topic_prefix=topic_prefix,
        device_id=device_id,
        device_name=device_name,
        tls=mqtt_tls,
    )

    object_ids: dict[str, str] = {}
    for key, app in apps:
        object_ids[key] = publisher.publish_discovery(key, app.app_name)
    now_playing_id = publisher.publish_now_playing_discovery()

    controller = PlaybackController()
    command_topic = publisher.subscribe_commands(controller.handle_command)
    volume_topic = publisher.subscribe_volume(controller.handle_volume_command)
    seek_topic = publisher.subscribe_seek(controller.handle_seek_command)
    mute_topic = publisher.subscribe_mute(controller.handle_mute_command)
    _LOGGER.info(
        "Playback control listening on %s, %s, %s, %s",
        command_topic,
        volume_topic,
        seek_topic,
        mute_topic,
    )
    media_player_id = publisher.publish_media_player_discovery()

    last_artwork_key: tuple[str, str] | None = None
    last_artwork_b64: str = ""
    last_active_key: str | None = None

    _LOGGER.info("Polling %s every %ss", ", ".join(k for k, _ in apps), poll_interval)
    while True:
        states: dict[str, tuple[str, MediaState]] = {}
        for key, app in apps:
            try:
                state = app.poll()
            except Exception:
                _LOGGER.exception("Error polling %s", key)
                continue
            publisher.publish_state(
                object_ids[key], state.player_state, state.is_playing, state.attributes
            )
            states[key] = (app.app_name, state)

        active = next(
            ((k, name, s) for k, (name, s) in states.items() if s.player_state == "playing"),
            None,
        )
        if not active:
            if (
                last_active_key
                and last_active_key in states
                and states[last_active_key][1].player_state == "paused"
            ):
                name, s = states[last_active_key]
                active = (last_active_key, name, s)
            else:
                active = next(
                    ((k, name, s) for k, (name, s) in states.items() if s.player_state == "paused"),
                    None,
                )
        if active:
            last_active_key = active[0]
        volume = get_volume()
        muted = get_muted()
        if active:
            key, source, state = active
            title = state.attributes.get(_TITLE_KEYS.get(key, "track"), "")
            subtitle = state.attributes.get("artist", state.attributes.get("show", ""))
            attrs = {"source": source, "title": title, "subtitle": subtitle}
            if "duration" in state.attributes:
                attrs["duration"] = state.attributes["duration"]
            if "elapsed" in state.attributes:
                attrs["elapsed"] = state.attributes["elapsed"]
            publisher.publish_state(now_playing_id, state.player_state, state.is_playing, attrs)
            if scrobble_tracker is not None:
                if key in scrobble_app_keys:
                    scrobble_tracker.update(
                        artist=subtitle,
                        track=title,
                        album=state.attributes.get("album", ""),
                        duration=_parse_float(state.attributes.get("duration")),
                        elapsed=_parse_float(state.attributes.get("elapsed")),
                        is_playing=state.is_playing,
                    )
                else:
                    scrobble_tracker.clear()
            artwork_key = (title, subtitle)
            albumart_b64: str | None = None
            if artwork_key != last_artwork_key:
                last_artwork_b64 = get_artwork_b64(nowplaying_bin)
                last_artwork_key = artwork_key
                albumart_b64 = last_artwork_b64
            publisher.publish_media_player_state(
                media_player_id,
                player_state=state.player_state,
                title=title,
                artist=subtitle,
                album=state.attributes.get("album", ""),
                media_type=_MEDIA_TYPES.get(key, "music"),
                duration=state.attributes.get("duration"),
                position=state.attributes.get("elapsed"),
                albumart_b64=albumart_b64,
                volume=volume,
                muted=muted,
            )
        else:
            publisher.publish_state(now_playing_id, "idle", False, {})
            if scrobble_tracker is not None:
                scrobble_tracker.clear()
            albumart_b64 = "" if last_artwork_key is not None else None
            last_artwork_key = None
            last_artwork_b64 = ""
            publisher.publish_media_player_state(
                media_player_id,
                player_state="idle",
                albumart_b64=albumart_b64,
                volume=volume,
                muted=muted,
            )

        time.sleep(poll_interval)


if __name__ == "__main__":
    main()
