"""
@file     config/test_security_settings.py
@module   Configuration and delivery
@description
  Tests of the typed settings.
  In plain words: settings come from the environment only, a secret has no default, and a wildcard origin is refused.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/config/test_security_settings.py
@lld-synced v0.1
@status   built
@story    US-SEC01-020, US-SEC01-022
@subtask  ST-SEC01-020-BE-01
"""
import re
from pathlib import Path

import pytest
from pydantic import ValidationError

from config.security_settings import SecuritySettings

ROOT = Path(__file__).resolve().parents[2]
SECRET_FIELDS = ("database_url", "redis_url", "postgres_password", "audit_hmac_key", "secret_cipher_key")
ENV_NAMES = [name.upper() for name in SecuritySettings.model_fields]


@pytest.fixture(autouse=True)
def clean_environment(monkeypatch, tmp_path):
    """Remove every settings name from the environment and run in an empty folder."""
    for name in ENV_NAMES:
        monkeypatch.delenv(name, raising=False)
    monkeypatch.chdir(tmp_path)


class TestSecuritySettings:
    """
    @class TestSecuritySettings
    @story US-SEC01-020, US-SEC01-022
    @subtask ST-SEC01-020-BE-01
    In plain words: the tests of the settings class.
    """

    def test_reads_typed_values_from_environment(self, monkeypatch):
        """
        @story US-SEC01-020
        In plain words: the environment decides the profile, the numbers and the origin list.
        """
        monkeypatch.setenv("ENVIRONMENT", "development")
        monkeypatch.setenv("OUTSIDE_CALL_TIMEOUT_SECONDS", "7.5")
        monkeypatch.setenv("CORS_ALLOWED_ORIGINS", "https://a.example, https://b.example")
        monkeypatch.setenv("TRUSTED_PROXIES", "10.0.0.1,10.0.0.2")
        settings = SecuritySettings.from_environment()
        assert settings.environment == "development"
        assert settings.outside_call_timeout_seconds == 7.5
        assert settings.cors_allowed_origins == ["https://a.example", "https://b.example"]
        assert settings.trusted_proxies == ["10.0.0.1", "10.0.0.2"]

    def test_closed_by_default(self):
        """
        @story US-SEC01-020
        In plain words: with nothing set, the profile is production, debug and docs are off, secure links are on.
        """
        settings = SecuritySettings.from_environment()
        assert settings.environment == "production"
        assert settings.debug is False and settings.docs_enabled is False
        assert settings.hsts_enabled is True and settings.redis_tls is True
        assert settings.database_ssl_mode == "verify-full"
        assert settings.cors_allowed_origins == []
        assert settings.log_retention_days == 90 and settings.audit_retention_months == 12

    @pytest.mark.parametrize("value", ["*", "https://a.example,*", " * "])
    def test_wildcard_origin_is_refused(self, monkeypatch, value):
        """
        @story US-SEC01-020
        In plain words: an origin list with a star never loads.
        """
        monkeypatch.setenv("CORS_ALLOWED_ORIGINS", value)
        with pytest.raises(ValidationError):
            SecuritySettings.from_environment()

    @pytest.mark.parametrize(("name", "value"), [("ENVIRONMENT", "staging-ish"), ("OUTSIDE_CALL_TIMEOUT_SECONDS", "soon"),
                                                 ("DATABASE_SSL_MODE", "disable")])
    def test_bad_value_is_refused(self, monkeypatch, name, value):
        """
        @story US-SEC01-020
        In plain words: a wrong type or an unknown mode stops the start instead of being guessed.
        """
        monkeypatch.setenv(name, value)
        with pytest.raises(ValidationError):
            SecuritySettings.from_environment()

    @pytest.mark.security
    def test_tc_sec01_022_s02_no_default_secret_and_environment_only(self, monkeypatch, tmp_path):
        """
        @tc TC-SEC01-022-S02
        @story US-SEC01-020, US-SEC01-022
        @ac AC-SEC01-022-02
        In plain words: no secret has a default value, a .env file in the folder is not read, and a value set in the
        environment is the one used; the repository example file holds names only.
        """
        settings = SecuritySettings.from_environment()
        for name in SECRET_FIELDS:
            assert getattr(settings, name) is None, f"{name} has a default"
        (tmp_path / ".env").write_text("POSTGRES_PASSWORD=from-file-synthetic\nENVIRONMENT=development\n", encoding="utf-8")
        from_folder = SecuritySettings.from_environment()
        assert from_folder.postgres_password is None and from_folder.environment == "production"
        monkeypatch.setenv("POSTGRES_PASSWORD", "from-env-synthetic")
        loaded = SecuritySettings.from_environment()
        assert loaded.postgres_password is not None
        assert loaded.postgres_password.get_secret_value() == "from-env-synthetic"
        assert "from-env-synthetic" not in repr(loaded) and "from-env-synthetic" not in str(loaded)
        for line in (ROOT / ".env.example").read_text(encoding="utf-8").splitlines():
            if line.strip() and not line.startswith("#"):
                assert re.fullmatch(r"[A-Z][A-Z0-9_]*=", line.strip()), f"value in .env.example: {line.split('=')[0]}"
        assert "JWT_SECRET" not in (ROOT / ".env.example").read_text(encoding="utf-8")
