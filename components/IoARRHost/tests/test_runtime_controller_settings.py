import os
from pathlib import Path
from secrets import token_urlsafe
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from ioarrhost.runtime_controller_service.config import (
    ControllerConfigurationError,
    ControllerSettings,
)


class ControllerStartupTests(TestCase):
    def setUp(self):
        account = Path(self.enterContext(TemporaryDirectory()))
        self.namespace_file = account / "namespace"
        self.namespace_file.write_text("field-services\n", encoding="utf-8")
        (account / "token").touch()
        (account / "ca.crt").touch()
        self.enterContext(patch.dict(os.environ, {
            "RUNTIME_CONTROLLER_SERVICE_ACCOUNT_ROOT": str(account),
            "RUNTIME_CONTROLLER_AUTH_TOKEN": token_urlsafe(32),
            "KUBERNETES_SERVICE_HOST": "kubernetes.test",
            "KUBERNETES_SERVICE_PORT_HTTPS": "6443",
        }, clear=True))

    def test_reads_mounted_namespace_and_cluster_endpoint(self):
        settings = ControllerSettings.from_env()
        self.assertEqual(settings.namespace, "field-services")
        self.assertEqual(settings.kubernetes_url, "https://kubernetes.test:6443")
        self.assertEqual(settings.kubernetes_ca_file, self.namespace_file.with_name("ca.crt"))
        self.assertEqual(settings.kubernetes_token_file, self.namespace_file.with_name("token"))

    def test_explicit_namespace_takes_precedence_over_the_mount(self):
        self.namespace_file.unlink()
        with self.assertRaisesRegex(ControllerConfigurationError, "namespace is required"):
            ControllerSettings.from_env()
        with patch.dict(os.environ, {"RUNTIME_CONTROLLER_NAMESPACE": "research"}):
            self.assertEqual(ControllerSettings.from_env().namespace, "research")

    def test_invalid_operating_limits_fail_at_startup(self):
        cases = [
            ("MAX_REPLICAS", "many", "numeric settings"),
            ("MAX_REPLICAS", "101", "between 1 and 100"),
            ("KUBERNETES_TIMEOUT_SECONDS", "0", "between 1 and 60"),
            ("LEASE_DURATION_SECONDS", "20", "at least twice"),
            ("LEASE_ACQUIRE_TIMEOUT_SECONDS", "90", "between 0.1 and 30"),
        ]
        for key, value, message in cases:
            with self.subTest(setting=key), patch.dict(os.environ, {"RUNTIME_CONTROLLER_" + key: value}):
                with self.assertRaisesRegex(ControllerConfigurationError, message):
                    ControllerSettings.from_env()
