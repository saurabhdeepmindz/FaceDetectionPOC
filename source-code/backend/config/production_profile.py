"""
@file     config/production_profile.py
@module   Configuration and delivery
@description
  stops start-up on debug, documentation endpoints, default credentials, wildcard origin, plain database or cache link.
  In plain words: stops start-up on debug, documentation endpoints, default credentials, wildcard origin, plain database or cache link.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/config/production_profile.py
@lld-synced v0.1
@status   built
@story    US-SEC01-022, US-SEC01-020
@subtask  ST-SEC01-022-BE-01
"""
from pydantic import SecretStr

from config.production_profile_error import ProductionProfileError
from config.security_settings import SecuritySettings

SECRET_SETTINGS = ("database_url", "platform_database_url", "redis_url", "postgres_password", "smtp_password", "audit_hmac_key", "secret_cipher_key")
EXAMPLE_VALUES = {
    "changeme", "change-me", "password", "passw0rd", "secret", "example", "default", "admin", "root",
    "postgres", "test", "12345678", "your-secret-here",
}
EXAMPLE_PREFIXES = ("changeme", "change-me", "example", "your-")


def _is_example(value: str) -> bool:
    text = value.strip().lower()
    return text in EXAMPLE_VALUES or text.startswith(EXAMPLE_PREFIXES)


def _password_of_link(value: str) -> str | None:
    """The password part of a link with user information, or None when there is none."""
    if "://" not in value or "@" not in value:
        return None
    userinfo = value.split("://", 1)[1].rsplit("@", 1)[0]
    return userinfo.split(":", 1)[1] if ":" in userinfo else None


class ProductionProfileValidator:
    """
    @class ProductionProfileValidator
    @story US-SEC01-022, US-SEC01-020
    @subtask ST-SEC01-022-BE-01
    @owasp A05 AC-SEC-PLT-27
    In plain words: stops start-up on debug, documentation endpoints, default credentials, wildcard origin,
    plain database or cache link.
    @dependencies SecuritySettings
    Class RTM: US-SEC01-022, US-SEC01-020 | ST-SEC01-022-BE-01 | no contract | A05 AC-SEC-PLT-27
    """

    def validate(self, settings: SecuritySettings, *, allow_docs: bool = False) -> None:
        """
        @method ProductionProfileValidator.validate
        @story US-SEC01-022, US-SEC01-020
        Step 1: in production, stop start-up (ProductionProfileError) when debug is on; documentation pages are
        on (unless explicitly permitted for a public API via allow_docs=True); a secret is an example value; an
        origin is a wildcard; the database mode is below verify-full; Redis has no TLS; HSTS is off. The error
        names settings, never values. Other environments pass.
        """
        if settings.environment != "production":
            return
        problems = self.problems(settings, allow_docs=allow_docs)
        if problems:
            raise ProductionProfileError(problems)

    def problems(self, settings: SecuritySettings, *, allow_docs: bool = False) -> list[str]:
        """Every open setting by name (empty when the profile is closed)."""
        open_switches = {
            "debug": settings.debug,
            "docs_enabled": settings.docs_enabled and not allow_docs,
            "hsts_enabled": not settings.hsts_enabled,
            "redis_tls": not settings.redis_tls,
            "database_ssl_mode": settings.database_ssl_mode != "verify-full",
            "cors_allowed_origins": any("*" in origin for origin in settings.cors_allowed_origins),
        }
        problems = [name for name, is_open in open_switches.items() if is_open]
        return problems + [f"{name} (example value)" for name in self._example_secrets(settings)]

    @staticmethod
    def _example_secrets(settings: SecuritySettings) -> list[str]:
        found: list[str] = []
        for name in SECRET_SETTINGS:
            secret = getattr(settings, name)
            if not isinstance(secret, SecretStr):
                continue
            value = secret.get_secret_value()
            password = _password_of_link(value)
            if _is_example(value) or (password is not None and _is_example(password)):
                found.append(name)
        return found
