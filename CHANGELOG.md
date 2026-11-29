# Changelog

## [3.4.0](https://github.com/zackwag/media2mqtt/compare/v3.3.0...v3.4.0) (2026-11-29)


### Features

* TLS and client certificate options for the MQTT connection ([#81](https://github.com/zackwag/media2mqtt/issues/81)) ([9ecc731](https://github.com/zackwag/media2mqtt/commit/9ecc73140c74e4a93775a8adecc835d84becf165))


### Bug Fixes

* treat an empty MQTT_PORT as unset ([#80](https://github.com/zackwag/media2mqtt/issues/80)) ([259e517](https://github.com/zackwag/media2mqtt/commit/259e5174bb0751dbfe60de3ebadf225b2de9675f))

## [3.3.0](https://github.com/zackwag/media2mqtt/compare/v3.2.0...v3.3.0) (2026-11-11)


### Features

* add mute support ([#77](https://github.com/zackwag/media2mqtt/issues/77)) ([04d3460](https://github.com/zackwag/media2mqtt/commit/04d346017b9dbf35582bf6941f2f60a87c506c12))


### Code Refactoring

* use pgrep for PodcastsApp process check ([#78](https://github.com/zackwag/media2mqtt/issues/78)) ([9554285](https://github.com/zackwag/media2mqtt/commit/95542857c4ecb755550f18afc305bb7931c131b9))

## [3.2.0](https://github.com/zackwag/media2mqtt/compare/v3.1.1...v3.2.0) (2026-11-11)


### Features

* publish album name to the media_player entity ([#75](https://github.com/zackwag/media2mqtt/issues/75)) ([52586d9](https://github.com/zackwag/media2mqtt/commit/52586d9af280117a7f5945a3be0b0e45304a67a5))

## [3.1.1](https://github.com/zackwag/media2mqtt/compare/v3.1.0...v3.1.1) (2026-11-11)


### Miscellaneous Chores

* **deps:** update paho-mqtt requirement ([b3e2551](https://github.com/zackwag/media2mqtt/commit/b3e25519903fbc04c2a48fb177f61794d37b649f))
* **deps:** update paho-mqtt requirement from &lt;3.0,&gt;=2.1.0 to &gt;=2.2.0,&lt;3.0 ([#74](https://github.com/zackwag/media2mqtt/issues/74)) ([b3e2551](https://github.com/zackwag/media2mqtt/commit/b3e25519903fbc04c2a48fb177f61794d37b649f))
* fix dependabot commit-message prefixes for conventional commits ([#72](https://github.com/zackwag/media2mqtt/issues/72)) ([3a191ff](https://github.com/zackwag/media2mqtt/commit/3a191ffba2ef22ce066eae908fadd27047706b0a))

## [3.1.0](https://github.com/zackwag/media2mqtt/compare/v3.0.0...v3.1.0) (2026-11-11)


### Features

* add seek support via nowplaying-cli ([#70](https://github.com/zackwag/media2mqtt/issues/70)) ([e97f0dd](https://github.com/zackwag/media2mqtt/commit/e97f0ddc964b54711a0e8fb21351d26b2209572a))

## [3.0.0](https://github.com/zackwag/media2mqtt/compare/v2.1.2...v3.0.0) (2026-11-10)


### ⚠ BREAKING CHANGES

* stop per-second recorder writes while playing ([#67](https://github.com/zackwag/media2mqtt/issues/67))

### Bug Fixes

* stop per-second recorder writes while playing ([#67](https://github.com/zackwag/media2mqtt/issues/67)) ([c833b91](https://github.com/zackwag/media2mqtt/commit/c833b91fe1466780a1b8f5c6cebb25b711188210))

## [2.1.2](https://github.com/zackwag/media2mqtt/compare/v2.1.1...v2.1.2) (2026-11-09)


### Bug Fixes

* only publish MQTT state topics when the payload changes ([#65](https://github.com/zackwag/media2mqtt/issues/65)) ([61a7aeb](https://github.com/zackwag/media2mqtt/commit/61a7aeb21ddffa88ccbd111beacc7febea64ef27))

## [2.1.1](https://github.com/zackwag/media2mqtt/compare/v2.1.0...v2.1.1) (2026-10-26)


### Bug Fixes

* **podcasts:** compute live elapsed time from frozen MediaRemote snapshot ([#63](https://github.com/zackwag/media2mqtt/issues/63)) ([f8e8be3](https://github.com/zackwag/media2mqtt/commit/f8e8be39bfc5ecc1678878dd18ec3db149272aa6))

## [2.1.0](https://github.com/zackwag/media2mqtt/compare/v2.0.1...v2.1.0) (2026-10-01)


### Features

* require nowplaying-cli ([#60](https://github.com/zackwag/media2mqtt/issues/60)) ([1c506c0](https://github.com/zackwag/media2mqtt/commit/1c506c00e3ca0489d86223c0208345d273765012))

## [2.0.1](https://github.com/zackwag/media2mqtt/compare/v2.0.0...v2.0.1) (2026-10-01)


### Bug Fixes

* **coordinator:** keep retained discovery on shutdown ([#58](https://github.com/zackwag/media2mqtt/issues/58)) ([962313d](https://github.com/zackwag/media2mqtt/commit/962313db1bce97dc7a3cdff8c245da4166f85962))

## [2.0.0](https://github.com/zackwag/media2mqtt/compare/v1.12.3...v2.0.0) (2026-09-30)


### ⚠ BREAKING CHANGES

* release 2.0.0 ([#56](https://github.com/zackwag/media2mqtt/issues/56))

### Miscellaneous Chores

* release 2.0.0 ([#56](https://github.com/zackwag/media2mqtt/issues/56)) ([ecfcbc1](https://github.com/zackwag/media2mqtt/commit/ecfcbc1f810420639e7c8d9db2c6eef3614bf2ac))

## [1.12.3](https://github.com/zackwag/media2mqtt/compare/v1.12.2...v1.12.3) (2026-09-30)


### Bug Fixes

* stop embedding the device name in entity names ([#50](https://github.com/zackwag/media2mqtt/issues/50)) ([a11b063](https://github.com/zackwag/media2mqtt/commit/a11b0639f9f8539d08ebf4c020c067d2f1e358b8))

## [1.12.2](https://github.com/zackwag/media2mqtt/compare/v1.12.1...v1.12.2) (2026-09-29)


### Bug Fixes

* **install:** copy playback_control.py and scrobbler.py into the install dir ([#48](https://github.com/zackwag/media2mqtt/issues/48)) ([4550469](https://github.com/zackwag/media2mqtt/commit/4550469458957b30f98bb0eb94a1474387b66a49))

## [1.12.1](https://github.com/zackwag/media2mqtt/compare/v1.12.0...v1.12.1) (2026-09-26)


### Bug Fixes

* handle Last.fm API errors sent with a non-2xx HTTP status ([#45](https://github.com/zackwag/media2mqtt/issues/45)) ([556c7dc](https://github.com/zackwag/media2mqtt/commit/556c7dce220977d1d1bfd96f09ac39a6ce0fbc1c))

## [1.12.0](https://github.com/zackwag/media2mqtt/compare/v1.11.1...v1.12.0) (2026-09-26)


### Features

* add Last.fm scrobbling ([#41](https://github.com/zackwag/media2mqtt/issues/41)) ([70f4622](https://github.com/zackwag/media2mqtt/commit/70f46223ada729df56d8174f3c699b3cfe507f85))

## [1.11.1](https://github.com/zackwag/media2mqtt/compare/v1.11.0...v1.11.1) (2026-09-26)


### Bug Fixes

* correct volume state topic key in grouped coordinator ([#42](https://github.com/zackwag/media2mqtt/issues/42)) ([3c81e41](https://github.com/zackwag/media2mqtt/commit/3c81e41b0e51604374c831cf87b5c8cbee183fed))

## [1.11.0](https://github.com/zackwag/media2mqtt/compare/v1.10.1...v1.11.0) (2026-09-25)


### Features

* add per-app sensors to the grouped coordinator ([#39](https://github.com/zackwag/media2mqtt/issues/39)) ([d959d79](https://github.com/zackwag/media2mqtt/commit/d959d796ddf0899489e897df11bf48ff4f4bcaca))

## [1.10.1](https://github.com/zackwag/media2mqtt/compare/v1.10.0...v1.10.1) (2026-09-25)


### Bug Fixes

* trigger release to sync coordinator homebrew formula ([#37](https://github.com/zackwag/media2mqtt/issues/37)) ([f48d6bb](https://github.com/zackwag/media2mqtt/commit/f48d6bb7ab7d140ea0fa6479b5ed533cdc378b03))

## [1.10.0](https://github.com/zackwag/media2mqtt/compare/v1.9.2...v1.10.0) (2026-09-25)


### Features

* add volume control and sticky source tracking ([#34](https://github.com/zackwag/media2mqtt/issues/34)) ([e204e99](https://github.com/zackwag/media2mqtt/commit/e204e99f782553230af8801a613706ee97418312))

## [1.9.2](https://github.com/zackwag/media2mqtt/compare/v1.9.1...v1.9.2) (2026-09-22)


### Bug Fixes

* prioritize playing app over paused in now_playing aggregation ([#29](https://github.com/zackwag/media2mqtt/issues/29)) ([76aa7e9](https://github.com/zackwag/media2mqtt/commit/76aa7e9560b2f75f6d087e0f6e9fc38e412a173c))

## [1.9.1](https://github.com/zackwag/media2mqtt/compare/v1.9.0...v1.9.1) (2026-09-21)


### Bug Fixes

* forward albumart when it changes, not just on device switch ([#27](https://github.com/zackwag/media2mqtt/issues/27)) ([d47d058](https://github.com/zackwag/media2mqtt/commit/d47d05852c8ddb4e6294e2c8a5c5c864bf9b2fcf))

## [1.9.0](https://github.com/zackwag/media2mqtt/compare/v1.8.0...v1.9.0) (2026-09-21)


### Features

* add grouped media_player coordinator for multi-Mac setups ([#25](https://github.com/zackwag/media2mqtt/issues/25)) ([67eb7d1](https://github.com/zackwag/media2mqtt/commit/67eb7d1627e29f7c60e3ff25f089e5e57cf39380))

## [1.8.0](https://github.com/zackwag/media2mqtt/compare/v1.7.0...v1.8.0) (2026-09-21)


### Features

* publish album art to the media_player entity ([#23](https://github.com/zackwag/media2mqtt/issues/23)) ([9446753](https://github.com/zackwag/media2mqtt/commit/94467539bce72494870f234609bdf4a81c65464c))

## [1.7.0](https://github.com/zackwag/media2mqtt/compare/v1.6.2...v1.7.0) (2026-09-21)


### Features

* publish MQTT discovery for a real media_player entity ([#21](https://github.com/zackwag/media2mqtt/issues/21)) ([99bee70](https://github.com/zackwag/media2mqtt/commit/99bee702f9e136369d7c23aad0b459776a0667d1))

## [1.6.2](https://github.com/zackwag/media2mqtt/compare/v1.6.1...v1.6.2) (2026-09-19)


### Bug Fixes

* keep now_playing title/artist while paused, not just playing ([#19](https://github.com/zackwag/media2mqtt/issues/19)) ([1208bf3](https://github.com/zackwag/media2mqtt/commit/1208bf36c38c49cbe77cd73f13b5c9a41318de1f))

## [1.6.1](https://github.com/zackwag/media2mqtt/compare/v1.6.0...v1.6.1) (2026-09-19)


### Bug Fixes

* **ci:** rewrite the url version directly, not a nonexistent version field ([#17](https://github.com/zackwag/media2mqtt/issues/17)) ([7bbe1d5](https://github.com/zackwag/media2mqtt/commit/7bbe1d52d06a93a5482fa6cc0ccf57fa3ff644a9))

## [1.6.0](https://github.com/zackwag/media2mqtt/compare/v1.5.0...v1.6.0) (2026-09-19)


### Features

* add MQTT playback control via nowplaying-cli ([#15](https://github.com/zackwag/media2mqtt/issues/15)) ([275080e](https://github.com/zackwag/media2mqtt/commit/275080e10c6d906dd13e39460cc55329b54a6e05))

## [1.5.0](https://github.com/zackwag/media2mqtt/compare/v1.4.2...v1.5.0) (2026-09-17)


### Features

* **ci:** add ruff lint + format check ([#13](https://github.com/zackwag/media2mqtt/issues/13)) ([b198317](https://github.com/zackwag/media2mqtt/commit/b198317401436bd0270d51800f079f08b408c9b3))

## [1.4.2](https://github.com/zackwag/media2mqtt/compare/v1.4.1...v1.4.2) (2026-09-17)


### Bug Fixes

* **ci:** wait for checks to actually register before polling for completion ([#11](https://github.com/zackwag/media2mqtt/issues/11)) ([f7dd6e6](https://github.com/zackwag/media2mqtt/commit/f7dd6e66e7679518d18777385c42781366869029))

## [1.4.1](https://github.com/zackwag/media2mqtt/compare/v1.4.0...v1.4.1) (2026-09-17)


### Bug Fixes

* **ci:** use RELEASE_PLEASE_TOKEN so releases trigger downstream workflows ([#9](https://github.com/zackwag/media2mqtt/issues/9)) ([1f655f4](https://github.com/zackwag/media2mqtt/commit/1f655f4d25e7044d645b398576a018717a2ca4d5))

## [1.4.0](https://github.com/zackwag/media2mqtt/compare/v1.3.0...v1.4.0) (2026-09-17)


### Features

* **ci:** adopt release-please ([#7](https://github.com/zackwag/media2mqtt/issues/7)) ([a45f788](https://github.com/zackwag/media2mqtt/commit/a45f788360f6801e6e325d557632218adb7a687a))


### Bug Fixes

* **ci:** route homebrew-tap update through a PR instead of a direct push ([#6](https://github.com/zackwag/media2mqtt/issues/6)) ([3a47d46](https://github.com/zackwag/media2mqtt/commit/3a47d4679041052c8bf606a97d5b3147aadf1bea))
