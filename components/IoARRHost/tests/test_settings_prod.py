import importlib
import os
import sys
from unittest.mock import patch

from django.test import SimpleTestCase

from ioarrhost.settings.env import cache_config, get_secret_env


PROD_SETTINGS_MODULE = "ioarrhost.settings.prod"
MIGRATION_SETTINGS_MODULE = "ioarrhost.settings.migration"


def _reload_prod_settings():
    sys.modules.pop(PROD_SETTINGS_MODULE, None)
    return importlib.import_module(PROD_SETTINGS_MODULE)


def _reload_migration_settings():
    sys.modules.pop(MIGRATION_SETTINGS_MODULE, None)
    return importlib.import_module(MIGRATION_SETTINGS_MODULE)


class ProductionSettingsTests(SimpleTestCase):
    def test_migration_settings_need_only_hardened_postgres_configuration(self):
        env = {
            "IOARRHOST_DATABASE_ENGINE": "postgresql",
            "IOARRHOST_DATABASE_HOST": "postgres.example.com",
            "IOARRHOST_DATABASE_PASSWORD": "database-secret",  # nosec B105.
            "IOARRHOST_DATABASE_SSLMODE": "verify-full",
            "IOARRHOST_DATABASE_SSLROOTCERT": "/run/secrets/postgres/ca.crt",
        }

        with patch.dict(os.environ, env, clear=True):
            migration = _reload_migration_settings()

        self.assertEqual(
            migration.DATABASES["default"]["ENGINE"],
            "django.db.backends.postgresql",
        )
        self.assertEqual(
            migration.DATABASES["default"]["OPTIONS"]["sslmode"],
            "verify-full",
        )
        self.assertEqual(
            migration.CACHES["default"]["BACKEND"],
            "django.core.cache.backends.locmem.LocMemCache",
        )

    def test_prod_settings_require_explicit_secure_values(self):
        env = {
            "DJANGO_SECRET_KEY": "prod-secret-key",  # nosec B105 - test fixture.
            "DJANGO_ALLOWED_HOSTS": "ioarrhost.example.com,api.ioarrhost.example.com",
            "DJANGO_CSRF_TRUSTED_ORIGINS": "https://ioarrhost.example.com",
            "GITHUB_TOKEN": "github-token",  # nosec B105 - test fixture.
            "GITHUB_WEBHOOK_SECRET": "github-webhook-secret",  # nosec B105 - test fixture.
            "APISIX_ADMIN_KEY": "apisix-admin-key",  # nosec B105 - test fixture.
            "IOARRHOST_API_TOKENS": "service-token",  # nosec B105 - test fixture.
            "IOARRHOST_ADMIN_API_TOKENS": "",
            "IOARRHOST_DATABASE_ENGINE": "postgresql",
            "IOARRHOST_DATABASE_HOST": "postgres.example.com",
            "IOARRHOST_DATABASE_PASSWORD": "database-secret",  # nosec B105
            "IOARRHOST_DATABASE_SSLMODE": "verify-full",
            "IOARRHOST_DATABASE_SSLROOTCERT": "/run/secrets/postgres/ca.crt",
            "VALKEY_URL": "rediss://ioarrhost:secret@valkey.example.com:6380/1",
        }

        with patch.dict(os.environ, env, clear=False):
            prod = _reload_prod_settings()

        self.assertFalse(prod.DEBUG)
        self.assertEqual(
            prod.ALLOWED_HOSTS,
            ["ioarrhost.example.com", "api.ioarrhost.example.com"],
        )
        self.assertEqual(
            prod.SECURE_PROXY_SSL_HEADER, ("HTTP_X_FORWARDED_PROTO", "https")
        )
        self.assertTrue(prod.SESSION_COOKIE_SECURE)
        self.assertTrue(prod.CSRF_COOKIE_SECURE)
        self.assertTrue(prod.SECURE_SSL_REDIRECT)
        self.assertEqual(prod.SECURE_HSTS_SECONDS, 31536000)
        self.assertTrue(prod.SECURE_HSTS_INCLUDE_SUBDOMAINS)
        self.assertTrue(prod.SECURE_HSTS_PRELOAD)
        self.assertEqual(prod.CSRF_TRUSTED_ORIGINS, ["https://ioarrhost.example.com"])
        self.assertEqual(prod.FORCE_SCRIPT_NAME, "/ioarrhost")
        self.assertEqual(prod.STATIC_URL, "/ioarrhost/static/")
        self.assertEqual(
            prod.DATABASES["default"]["ENGINE"],
            "django.db.backends.postgresql",
        )
        self.assertEqual(prod.DATABASES["default"]["OPTIONS"]["sslmode"], "verify-full")
        self.assertEqual(prod.DATABASES["default"]["OPTIONS"]["connect_timeout"], 3)
        self.assertEqual(
            prod.CACHES["default"]["OPTIONS"],
            {"socket_connect_timeout": 2.0, "socket_timeout": 2.0},
        )
        self.assertEqual(
            prod.CACHES["default"]["LOCATION"],
            "rediss://ioarrhost:secret@valkey.example.com:6380/1",
        )

    def test_prod_settings_reject_sqlite_database(self):
        env = {
            "DJANGO_SECRET_KEY": "prod-secret-key",  # nosec B105 - test fixture.
            "DJANGO_ALLOWED_HOSTS": "ioarrhost.example.com",
            "DJANGO_CSRF_TRUSTED_ORIGINS": "https://ioarrhost.example.com",
            "GITHUB_TOKEN": "github-token",  # nosec B105 - test fixture.
            "GITHUB_WEBHOOK_SECRET": "github-webhook-secret",  # nosec B105.
            "APISIX_ADMIN_KEY": "apisix-admin-key",  # nosec B105 - test fixture.
            "IOARRHOST_API_TOKENS": "service-token",  # nosec B105 - test fixture.
            "IOARRHOST_DATABASE_ENGINE": "sqlite",
        }

        with patch.dict(os.environ, env, clear=False), self.assertRaises(RuntimeError):
            _reload_prod_settings()

    def test_prod_settings_reject_wildcard_allowed_hosts(self):
        env = {
            "DJANGO_SECRET_KEY": "prod-secret-key",  # nosec B105 - test fixture.
            "DJANGO_ALLOWED_HOSTS": "*",
            "DJANGO_CSRF_TRUSTED_ORIGINS": "https://ioarrhost.example.com",
        }

        with patch.dict(os.environ, env, clear=False), self.assertRaises(RuntimeError):
            _reload_prod_settings()

    def test_prod_settings_accept_complete_oidc_without_static_api_token(self):
        env = {
            "DJANGO_SECRET_KEY": "prod-secret-key",  # nosec B105 - test fixture.
            "DJANGO_ALLOWED_HOSTS": "ioarrhost.example.com",
            "DJANGO_CSRF_TRUSTED_ORIGINS": "https://ioarrhost.example.com",
            "GITHUB_TOKEN": "github-token",  # nosec B105 - test fixture.
            "GITHUB_WEBHOOK_SECRET": "github-webhook-secret",  # nosec B105.
            "APISIX_ADMIN_KEY": "apisix-admin-key",  # nosec B105.
            "IOARRHOST_API_TOKENS": "",
            "IOARRHOST_ADMIN_API_TOKENS": "",
            "IOARRHOST_DATABASE_ENGINE": "postgresql",
            "IOARRHOST_DATABASE_HOST": "postgres.example.com",
            "IOARRHOST_DATABASE_PASSWORD": "database-secret",  # nosec B105.
            "IOARRHOST_DATABASE_SSLMODE": "verify-full",
            "IOARRHOST_DATABASE_SSLROOTCERT": "/run/secrets/postgres/ca.crt",
            "VALKEY_URL": "rediss://ioarrhost:secret@valkey.example.com:6380/1",
            "IOARRHOST_OIDC_INTROSPECTION_URL": (
                "https://identity.example.com/oauth2/introspect"
            ),
            "IOARRHOST_OIDC_ISSUER": "https://identity.example.com",
            "IOARRHOST_OIDC_AUDIENCE": "ioarr-production",
            "IOARRHOST_OIDC_CLIENT_ID": "ioarrhost",
            "IOARRHOST_OIDC_CLIENT_SECRET": "oidc-client-secret",  # nosec B105.
            "IOARRHOST_OIDC_READ_GROUPS": "ioarr-readers",
            "IOARRHOST_OIDC_ADMIN_GROUPS": "ioarr-operators",
        }

        with patch.dict(os.environ, env, clear=False):
            prod = _reload_prod_settings()

        self.assertEqual(
            prod.IOARRHOST_OIDC_INTROSPECTION_URL,
            "https://identity.example.com/oauth2/introspect",
        )

    def test_prod_settings_validate_oidc_completeness_after_secret_loading(self):
        env = {
            "DJANGO_SECRET_KEY": "prod-secret-key",  # nosec B105 - test fixture.
            "DJANGO_ALLOWED_HOSTS": "ioarrhost.example.com",
            "DJANGO_CSRF_TRUSTED_ORIGINS": "https://ioarrhost.example.com",
            "GITHUB_TOKEN": "github-token",  # nosec B105 - test fixture.
            "GITHUB_WEBHOOK_SECRET": "github-webhook-secret",  # nosec B105.
            "APISIX_ADMIN_KEY": "apisix-admin-key",  # nosec B105.
            "IOARRHOST_API_TOKENS": "",
            "IOARRHOST_ADMIN_API_TOKENS": "",
            "IOARRHOST_DATABASE_ENGINE": "postgresql",
            "IOARRHOST_DATABASE_HOST": "postgres.example.com",
            "IOARRHOST_DATABASE_PASSWORD": "database-secret",  # nosec B105.
            "IOARRHOST_DATABASE_SSLMODE": "verify-full",
            "IOARRHOST_DATABASE_SSLROOTCERT": "/run/secrets/postgres/ca.crt",
            "VALKEY_URL": "rediss://ioarrhost:secret@valkey.example.com:6380/1",
            "IOARRHOST_OIDC_INTROSPECTION_URL": (
                "https://identity.example.com/oauth2/introspect"
            ),
            "IOARRHOST_OIDC_ISSUER": "https://identity.example.com",
            "IOARRHOST_OIDC_AUDIENCE": "ioarr-production",
            "IOARRHOST_OIDC_CLIENT_ID": "ioarrhost",
            "IOARRHOST_OIDC_CLIENT_SECRET": "unresolved-secret",  # nosec B105.
            "IOARRHOST_OIDC_READ_GROUPS": "ioarr-readers",
        }

        def resolve_secret(name, default=None, *, allow_placeholder=True):
            if name == "IOARRHOST_OIDC_CLIENT_SECRET":
                return "resolved-oidc-secret"
            return get_secret_env(
                name,
                default,
                allow_placeholder=allow_placeholder,
            )

        with (
            patch.dict(os.environ, env, clear=True),
            patch(
                "ioarrhost.settings.env.get_secret_env",
                side_effect=resolve_secret,
            ),
        ):
            prod = _reload_prod_settings()

        self.assertEqual(
            prod.oidc_values["IOARRHOST_OIDC_CLIENT_SECRET"],
            "resolved-oidc-secret",
        )
        self.assertEqual(
            prod.IOARRHOST_OIDC_CLIENT_SECRET,
            "resolved-oidc-secret",
        )

    def test_prod_settings_reject_unencrypted_valkey(self):
        env = {
            "DJANGO_SECRET_KEY": "prod-secret-key",  # nosec B105 - test fixture.
            "DJANGO_ALLOWED_HOSTS": "ioarrhost.example.com",
            "DJANGO_CSRF_TRUSTED_ORIGINS": "https://ioarrhost.example.com",
            "GITHUB_TOKEN": "github-token",  # nosec B105 - test fixture.
            "GITHUB_WEBHOOK_SECRET": "github-webhook-secret",  # nosec B105.
            "APISIX_ADMIN_KEY": "apisix-admin-key",  # nosec B105.
            "IOARRHOST_API_TOKENS": "service-token",  # nosec B105.
            "IOARRHOST_DATABASE_ENGINE": "postgresql",
            "IOARRHOST_DATABASE_HOST": "postgres.example.com",
            "IOARRHOST_DATABASE_PASSWORD": "database-secret",  # nosec B105.
            "IOARRHOST_DATABASE_SSLMODE": "verify-full",
            "IOARRHOST_DATABASE_SSLROOTCERT": "/run/secrets/postgres/ca.crt",
            "VALKEY_URL": "redis://valkey.example.com:6379/1",
        }

        with (
            patch.dict(os.environ, env, clear=False),
            self.assertRaisesRegex(RuntimeError, "rediss://"),
        ):
            _reload_prod_settings()

    def test_prod_settings_reject_valkey_tls_verification_override(self):
        env = {
            "DJANGO_SECRET_KEY": "prod-secret-key",  # nosec B105 - test fixture.
            "DJANGO_ALLOWED_HOSTS": "ioarrhost.example.com",
            "DJANGO_CSRF_TRUSTED_ORIGINS": "https://ioarrhost.example.com",
            "GITHUB_TOKEN": "github-token",  # nosec B105 - test fixture.
            "GITHUB_WEBHOOK_SECRET": "github-webhook-secret",  # nosec B105.
            "APISIX_ADMIN_KEY": "apisix-admin-key",  # nosec B105.
            "IOARRHOST_API_TOKENS": "service-token",  # nosec B105.
            "IOARRHOST_DATABASE_ENGINE": "postgresql",
            "IOARRHOST_DATABASE_HOST": "postgres.example.com",
            "IOARRHOST_DATABASE_PASSWORD": "database-secret",  # nosec B105.
            "IOARRHOST_DATABASE_SSLMODE": "verify-full",
            "IOARRHOST_DATABASE_SSLROOTCERT": "/run/secrets/postgres/ca.crt",
            "VALKEY_URL": (
                "rediss://session-user:secret@valkey.example.com:6380/1"
                "?ssl_cert_reqs=none"
            ),
        }

        with (
            patch.dict(os.environ, env, clear=False),
            self.assertRaisesRegex(RuntimeError, "authenticated rediss://"),
        ):
            _reload_prod_settings()

    def test_non_production_cache_keeps_plaintext_development_compatibility(self):
        with patch.dict(
            os.environ,
            {"VALKEY_URL": "redis://valkey:6379/1"},
            clear=False,
        ):
            config = cache_config()

        self.assertEqual(config.valkey_url, "redis://valkey:6379/1")

    def test_prod_settings_require_at_least_one_api_token(self):
        env = {
            "DJANGO_SECRET_KEY": "prod-secret-key",  # nosec B105 - test fixture.
            "DJANGO_ALLOWED_HOSTS": "ioarrhost.example.com",
            "DJANGO_CSRF_TRUSTED_ORIGINS": "https://ioarrhost.example.com",
            "GITHUB_TOKEN": "github-token",  # nosec B105 - test fixture.
            "GITHUB_WEBHOOK_SECRET": "github-webhook-secret",  # nosec B105 - test fixture.
            "APISIX_ADMIN_KEY": "apisix-admin-key",  # nosec B105 - test fixture.
            "IOARRHOST_API_TOKENS": "",
            "IOARRHOST_ADMIN_API_TOKENS": "",
        }

        with patch.dict(os.environ, env, clear=False), self.assertRaises(RuntimeError):
            _reload_prod_settings()
