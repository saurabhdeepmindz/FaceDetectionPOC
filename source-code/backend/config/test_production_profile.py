"""
@file     config/test_production_profile.py
@module   Configuration and delivery
@description
  stops start-up on debug, documentation endpoints, default credentials, wildcard origin, plain database or cache link.
  In plain words: stops start-up on debug, documentation endpoints, default credentials, wildcard origin, plain database or cache link.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/config/test_production_profile.py
@lld-synced v0.1
@status   built
@story    US-SEC01-022, US-SEC01-020
@subtask  ST-SEC01-022-BE-01
"""
import pytest
from pydantic import SecretStr

from config.production_profile import ProductionProfileValidator
from config.production_profile_error import ProductionProfileError
from config.security_settings import SecuritySettings

GOOD = {
    "environment": "production",
    "database_url": SecretStr("postgresql://app:test-only-9f3k2@db.internal/x"),
    "audit_hmac_key": SecretStr("k9" * 16),
}


def _settings(**changes) -> SecuritySettings:
    return SecuritySettings(**{**GOOD, **changes})


def _refused(settings) -> str:
    with pytest.raises(ProductionProfileError) as caught:
        ProductionProfileValidator().validate(settings)
    return str(caught.value)


class TestProductionProfileValidator:
    """
    @class TestProductionProfileValidator
    @story US-SEC01-022, US-SEC01-020
    @subtask ST-SEC01-022-BE-01
    In plain words: the production profile is checked one rule at a time; each open setting stops start-up.
    """

    def test_closed_profile_passes(self):
        """
        @story US-SEC01-022
        @ac AC-SEC01-022-01
        In plain words: the shipped closed profile is accepted.
        """
        ProductionProfileValidator().validate(_settings())

    @pytest.mark.parametrize(
        ("change", "name"),
        [
            ({"debug": True}, "debug"),
            ({"docs_enabled": True}, "docs_enabled"),
            ({"database_ssl_mode": "require"}, "database_ssl_mode"),
            ({"database_ssl_mode": "verify-ca"}, "database_ssl_mode"),
            ({"redis_tls": False}, "redis_tls"),
            ({"hsts_enabled": False}, "hsts_enabled"),
        ],
    )
    def test_open_switch_stops_start_up(self, change, name):
        """
        @story US-SEC01-022
        @ac AC-SEC01-022-01
        In plain words: debug, documentation pages, a weak database link, plain Redis or no HSTS each stop start-up.
        """
        assert name in _refused(_settings(**change))

    @pytest.mark.parametrize("value", ["changeme", "CHANGEME", "password", "secret", "example", "change-me-please"])
    def test_example_secret_stops_start_up(self, value):
        """
        @story US-SEC01-022
        @ac AC-SEC01-022-01
        In plain words: a secret that is still an example value stops start-up.
        """
        assert "audit_hmac_key" in _refused(_settings(audit_hmac_key=SecretStr(value)))

    def test_example_password_inside_database_link_stops_start_up(self):
        """
        @story US-SEC01-022
        @ac AC-SEC01-022-01
        In plain words: a database link whose password is an example value stops start-up.
        """
        link = SecretStr("postgresql://app:changeme@db/x")  # test-only-value
        assert "database_url" in _refused(_settings(database_url=link))

    def test_wildcard_origin_stops_start_up(self):
        """
        @story US-SEC01-022
        @ac AC-SEC01-022-01
        In plain words: a star in the origin list (set around the normal check) stops start-up.
        """
        settings = SecuritySettings.model_construct(**{**_settings().model_dump(), "cors_allowed_origins": ["*"]})
        assert "cors_allowed_origins" in _refused(settings)

    def test_message_names_settings_and_never_values(self):
        """
        @story US-SEC01-022
        In plain words: the stop message lists setting names, never a secret value.
        """
        message = _refused(_settings(debug=True, audit_hmac_key=SecretStr("changeme")))
        assert "debug" in message and "audit_hmac_key" in message and "changeme" not in message

    @pytest.mark.parametrize("environment", ["development", "test"])
    def test_other_environments_are_not_checked(self, environment):
        """
        @story US-SEC01-022
        In plain words: on a laptop or in tests the open switches are allowed.
        """
        ProductionProfileValidator().validate(_settings(environment=environment, debug=True, redis_tls=False))

    def test_allow_docs_permits_swagger_while_keeping_other_rules_enforced(self):
        """
        @story US-SEC01-022
        In plain words: a public API opting into allow_docs may serve Swagger in production, while debug and weak TLS remain blocked.
        """
        ProductionProfileValidator().validate(_settings(docs_enabled=True), allow_docs=True)
        with pytest.raises(ProductionProfileError) as caught:
            ProductionProfileValidator().validate(_settings(docs_enabled=True, debug=True, redis_tls=False), allow_docs=True)
        assert "debug" in str(caught.value) and "redis_tls" in str(caught.value) and "docs_enabled" not in str(caught.value)
