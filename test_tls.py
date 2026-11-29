from unittest.mock import patch

import pytest

import coordinator
import main


@pytest.fixture(params=[main, coordinator], ids=["main", "coordinator"])
def tls_from_env(request):
    return request.param._mqtt_tls_from_env


# --- MQTT TLS env vars ---


class TestMqttTlsFromEnv:
    def test_off_by_default(self, tls_from_env):
        assert tls_from_env({}) is None

    @pytest.mark.parametrize("val", ["false", "0", "no", ""])
    def test_explicit_false_is_off(self, tls_from_env, val):
        assert tls_from_env({"MQTT_TLS": val}) is None

    @pytest.mark.parametrize("val", ["true", "TRUE", "1", "yes"])
    def test_flag_uses_system_trust_store(self, tls_from_env, val):
        assert tls_from_env({"MQTT_TLS": val}) == {
            "ca_certs": None,
            "certfile": None,
            "keyfile": None,
        }

    def test_ca_cert_implies_tls(self, tls_from_env):
        assert tls_from_env({"MQTT_CA_CERT": "/certs/ca.crt"}) == {
            "ca_certs": "/certs/ca.crt",
            "certfile": None,
            "keyfile": None,
        }

    def test_client_certificate(self, tls_from_env):
        env = {
            "MQTT_CA_CERT": "/certs/ca.crt",
            "MQTT_CLIENT_CERT": "/certs/client.crt",
            "MQTT_CLIENT_KEY": "/certs/client.key",
        }
        assert tls_from_env(env) == {
            "ca_certs": "/certs/ca.crt",
            "certfile": "/certs/client.crt",
            "keyfile": "/certs/client.key",
        }

    @pytest.mark.parametrize("only", ["MQTT_CLIENT_CERT", "MQTT_CLIENT_KEY"])
    def test_cert_and_key_must_be_set_together(self, tls_from_env, only):
        with pytest.raises(ValueError, match="must be set together"):
            tls_from_env({only: "/certs/client.pem"})

    def test_false_with_cert_files_is_rejected(self, tls_from_env):
        with pytest.raises(ValueError, match="MQTT_TLS is false but MQTT_CA_CERT"):
            tls_from_env({"MQTT_TLS": "false", "MQTT_CA_CERT": "/certs/ca.crt"})

    def test_unrecognized_value_is_rejected(self, tls_from_env):
        with pytest.raises(ValueError, match="true or false"):
            tls_from_env({"MQTT_TLS": "ture"})


# --- tls_set on the paho client ---

TLS = {"ca_certs": "/certs/ca.crt", "certfile": None, "keyfile": None}


def _make_publisher(tls):
    from mqtt_publisher import MqttPublisher

    return MqttPublisher(
        "broker", 8883, None, None, "homeassistant", "media2mqtt", "abc", "Mac", tls
    )


def _make_coordinator(tls):
    return coordinator.Coordinator(
        "broker", 8883, None, None, "homeassistant", "media2mqtt", "Now Playing", "media2mqtt", tls
    )


@pytest.mark.parametrize(
    ("client_path", "make"),
    [
        ("mqtt_publisher.mqtt.Client", _make_publisher),
        ("coordinator.mqtt.Client", _make_coordinator),
    ],
    ids=["publisher", "coordinator"],
)
class TestClientTls:
    def test_no_tls_by_default(self, client_path, make):
        with patch(client_path) as MockClient, patch("mqtt_publisher._get_mac_model"):
            make(None)
            MockClient.return_value.tls_set.assert_not_called()

    def test_tls_set_before_connect(self, client_path, make):
        with patch(client_path) as MockClient, patch("mqtt_publisher._get_mac_model"):
            make(TLS)
            client = MockClient.return_value
            client.tls_set.assert_called_once_with(**TLS)
            calls = [c[0] for c in client.method_calls]
            assert calls.index("tls_set") < calls.index("connect")

    def test_bad_cert_exits_cleanly(self, client_path, make):
        with patch(client_path) as MockClient, patch("mqtt_publisher._get_mac_model"):
            MockClient.return_value.tls_set.side_effect = FileNotFoundError("/certs/ca.crt")
            with pytest.raises(SystemExit):
                make(TLS)
            MockClient.return_value.connect.assert_not_called()
