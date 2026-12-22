import importlib
import sys
from unittest.mock import patch

import pytest


def _reload_prod(monkeypatch: pytest.MonkeyPatch, env_vars: dict[str, str]):
    for key in [
        "ALLOWED_HOSTS",
        "CSRF_TRUSTED_ORIGINS",
        "RENDER_EXTERNAL_HOSTNAME",
        "CACHE_REDIS_URL",
        "REDIS_URL",
        "SENTRY_DSN",
        "DJANGO_SECRET_KEY",
    ]:
        monkeypatch.delenv(key, raising=False)
    for key, value in env_vars.items():
        monkeypatch.setenv(key, value)
    sys.modules.pop("config.settings.prod", None)
    return importlib.import_module("config.settings.prod")


def test_prod_auto_trusts_render_hostname_and_uses_safe_fallbacks(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    prod = _reload_prod(
        monkeypatch,
        {
            "DJANGO_SECRET_KEY": "prod-test-secret-key-at-least-50-characters-long-123456",
            "RENDER_EXTERNAL_HOSTNAME": "mini-ticketdesk-web.onrender.com",
            "CACHE_REDIS_URL": "",
            "REDIS_URL": "",
            "SENTRY_DSN": "",
        },
    )

    assert prod.DEBUG is False
    assert "mini-ticketdesk-web.onrender.com" in prod.ALLOWED_HOSTS
    assert "https://mini-ticketdesk-web.onrender.com" in prod.CSRF_TRUSTED_ORIGINS
    assert prod.SECURE_SSL_REDIRECT is True
    assert prod.SESSION_COOKIE_SECURE is True
    assert prod.CSRF_COOKIE_SECURE is True
    assert prod.CACHES["default"]["BACKEND"] == "django.core.cache.backends.locmem.LocMemCache"
    assert prod.CELERY_TASK_ALWAYS_EAGER is True


def test_prod_uses_redis_and_initializes_sentry_when_configured(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    with patch("sentry_sdk.init") as mock_sentry_init:
        prod = _reload_prod(
            monkeypatch,
            {
                "DJANGO_SECRET_KEY": "prod-test-secret-key-at-least-50-characters-long-123456",
                "ALLOWED_HOSTS": "ticketdesk.example.com",
                "CACHE_REDIS_URL": "redis://redis:6379/1",
                "REDIS_URL": "redis://redis:6379/0",
                "SENTRY_DSN": "https://public@sentry.io/123456",
            },
        )

    assert prod.CACHES["default"]["BACKEND"] == "django.core.cache.backends.redis.RedisCache"
    mock_sentry_init.assert_called_once()
