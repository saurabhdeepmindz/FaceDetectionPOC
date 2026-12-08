"""
@file     tests/security/test_production_profile.py
@module   Configuration and delivery
@description
  the production profile is closed by default, each open switch stops start-up, and each environment reads its own settings.
  In plain words: the production profile is closed by default, each open switch stops start-up, and each environment reads its own settings.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_production_profile.py
@lld-synced v0.1
@status   built
@story    US-SEC01-022
@subtask  ST-SEC01-022-BE-03
"""
import re
from pathlib import Path

import pytest

from config.production_profile import ProductionProfileValidator
from config.production_profile_error import ProductionProfileError
from config.security_settings import SecuritySettings

ROOT = Path(__file__).resolve().parents[3]
OPEN_SWITCHES = {
    "DEBUG": "true",
    "DOCS_ENABLED": "true",
    "HSTS_ENABLED": "false",
    "REDIS_TLS": "false",
    "DATABASE_SSL_MODE": "prefer",
    "AUDIT_HMAC_KEY": "changeme",
}
ALL_SETTING_NAMES = [name.upper() for name in SecuritySettings.model_fields]


@pytest.fixture
def clean_environment(monkeypatch):
    for name in ALL_SETTING_NAMES:
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("ENVIRONMENT", "production")
    return monkeypatch


class TestProductionProfile:
    """
    @class TestProductionProfile
    @story US-SEC01-022, US-SEC01-020
    @subtask ST-SEC01-022-BE-03
    In plain words: the real settings entry point gives a closed profile, and opening any switch stops start-up.
    """

    def test_production_profile_is_closed(self, clean_environment):
        """
        @tc TC-SEC01-022-S01
        @story US-SEC01-022
        @ac AC-SEC01-022-01
        In plain words: with nothing set, the settings read from the environment are closed and accepted.
        """
        settings = SecuritySettings.from_environment()
        ProductionProfileValidator().validate(settings)
        assert settings.debug is False and settings.docs_enabled is False
        assert all(getattr(settings, name) is None for name in ("database_url", "audit_hmac_key", "secret_cipher_key"))

    @pytest.mark.parametrize(("name", "value"), sorted(OPEN_SWITCHES.items()))
    def test_each_open_switch_stops_start_up(self, clean_environment, name, value):
        """
        @tc TC-SEC01-022-S01
        @story US-SEC01-022
        @ac AC-SEC01-022-01
        In plain words: debug, documentation pages, no HSTS, plain Redis, a weak database link or an example
        secret, set through the environment, each stop start-up in production.
        """
        clean_environment.setenv(name, value)
        with pytest.raises(ProductionProfileError) as caught:
            ProductionProfileValidator().validate(SecuritySettings.from_environment())
        assert "changeme" not in str(caught.value)

    def test_wildcard_origin_cannot_be_set_at_all(self, clean_environment):
        """
        @tc TC-SEC01-022-S01
        @story US-SEC01-022
        @ac AC-SEC01-022-01
        In plain words: a star in the origin list is refused when the settings are read.
        """
        clean_environment.setenv("CORS_ALLOWED_ORIGINS", "https://a.example,*")
        with pytest.raises(ValueError, match="wildcard"):
            SecuritySettings.from_environment()

    def test_settings_come_from_the_environment_not_from_the_repository(self, clean_environment):
        """
        @tc TC-SEC01-022-S02
        @story US-SEC01-022
        @ac AC-SEC01-022-02
        In plain words: no secret has a default; each environment reads its own value from its own environment.
        """
        assert SecuritySettings.from_environment().database_url is None
        clean_environment.setenv("ENVIRONMENT", "development")
        clean_environment.setenv("DEBUG", "true")
        assert SecuritySettings.from_environment().debug is True
        ProductionProfileValidator().validate(SecuritySettings.from_environment())

    def test_example_file_holds_names_only(self):
        """
        @tc TC-SEC01-022-S02
        @story US-SEC01-022
        @ac AC-SEC01-022-02
        In plain words: the example environment file in the repository lists names with no value.
        """
        lines = (ROOT / ".env.example").read_text(encoding="utf-8").splitlines()
        assignments = [line.strip() for line in lines if line.strip() and not line.startswith("#")]
        assert assignments and all(re.fullmatch(r"[A-Z][A-Z0-9_]*=", line) for line in assignments)
