"""
@file     config/security_settings.py
@module   Configuration and delivery
@description
  Typed settings (profile, TLS modes, CORS list, timings, limits, retention) read from the environment only.
  In plain words: every setting comes from the environment; no secret or password has a default; a star is not
  allowed as an origin; `.env.example` lists names only.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/config/security_settings.py
@lld-synced v0.1
@status   built
@story    US-SEC01-020, US-SEC01-022
@subtask  ST-SEC01-020-BE-01
"""
from typing import Annotated, Literal

from pydantic import Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict

TextList = Annotated[list[str], NoDecode]
NumberList = Annotated[list[int], NoDecode]


class SecuritySettings(BaseSettings):
    """
    @class SecuritySettings
    @story US-SEC01-020, US-SEC01-022
    @subtask ST-SEC01-020-BE-01
    @owasp A05 AC-SEC-PLT-29
    In plain words: the one typed place for security settings; closed by default (production profile).
    @dependencies pydantic-settings
    Class RTM: US-SEC01-020, US-SEC01-022 | ST-SEC01-020-BE-01 | no contract | A05 AC-SEC-PLT-29
    """

    model_config = SettingsConfigDict(env_file=None, extra="ignore", case_sensitive=False, frozen=True)

    # Profile and switches (closed by default)
    environment: Literal["development", "test", "production"] = "production"
    debug: bool = False
    docs_enabled: bool = False
    pipeline_stand_ins: bool = False
    hsts_enabled: bool = True
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"

    # Secrets and links: no default value (rule B12); None means not set
    database_url: SecretStr | None = None
    platform_database_url: SecretStr | None = None  # the connection of the platform role (services that run before sign-in)
    redis_url: SecretStr | None = None
    smtp_password: SecretStr | None = None  # the mail server password (CD-12)
    console_base_url: str | None = None  # the console address put in mailed links
    smtp_host: str | None = None
    smtp_port: int = Field(default=587, ge=1, le=65535)
    smtp_username: str | None = None
    smtp_from: str | None = None
    smtp_starttls: bool = True  # encrypted mail connection; off only for a local test server
    postgres_password: SecretStr | None = None
    audit_hmac_key: SecretStr | None = None
    secret_cipher_key: SecretStr | None = None

    # Transport (TLS modes for the database, cache and outside calls)
    database_ssl_mode: Literal["verify-full", "verify-ca", "require", "prefer"] = "verify-full"
    redis_tls: bool = True
    outside_tls_verify: bool = True
    tls_minimum_version: Literal["1.2", "1.3"] = "1.2"
    trusted_proxies: TextList = Field(default_factory=list)

    # Browser access
    cors_allowed_origins: TextList = Field(default_factory=list)
    console_header_name: str = "X-FDAPI-Console"

    # Timings and limits (Suggested numbers, change by setting only)
    outside_call_timeout_seconds: float = Field(default=5.0, gt=0)
    outside_call_tries: int = Field(default=3, ge=1)
    outside_call_base_wait_seconds: float = Field(default=0.2, ge=0)
    breaker_failures: int = Field(default=5, ge=1)
    breaker_open_seconds: int = Field(default=30, ge=1)
    max_image_megabytes: int = Field(default=12, ge=1)
    max_image_pixels: int = Field(default=1280, ge=1)
    max_request_megabytes: int = Field(default=50, ge=1)
    rate_limit_per_minute: int = Field(default=600, ge=1)
    enforce_monthly_allowance: bool = Field(default=False)  # stop checks at 100 per cent of the allowance (the owner has not decided stop or warn only)
    max_page_size: int = Field(default=100, ge=1)
    password_hash_time_cost: int = Field(default=3, ge=1)
    password_hash_memory_kib: int = Field(default=65536, ge=8)
    password_hash_parallelism: int = Field(default=4, ge=1)
    mfa_required_roles: NumberList = Field(default_factory=lambda: [10001, 20001])
    refusal_alert_threshold: int = Field(default=20, ge=1)
    refusal_alert_window_minutes: int = Field(default=5, ge=1)
    export_max_days: int = Field(default=31, ge=1)
    export_max_rows: int = Field(default=100_000, ge=1)

    # Retention (log store 3 months, audit log 12 months: two settings)
    log_retention_days: int = Field(default=90, ge=1)
    audit_retention_months: int = Field(default=12, ge=1)

    @field_validator("trusted_proxies", "cors_allowed_origins", mode="before")
    @classmethod
    def _split_list(cls, value: object) -> object:
        """A comma separated text becomes a list of trimmed items."""
        if isinstance(value, str):
            return [item.strip() for item in value.split(",") if item.strip()]
        return value

    @field_validator("mfa_required_roles", mode="before")
    @classmethod
    def _split_numbers(cls, value: object) -> object:
        """A comma separated text becomes a list of whole numbers."""
        if isinstance(value, str):
            return [int(item) for item in value.split(",") if item.strip()]
        return value

    @field_validator("cors_allowed_origins")
    @classmethod
    def _no_wildcard_origin(cls, value: list[str]) -> list[str]:
        """Never allow a star, alone or inside an origin."""
        if any("*" in origin for origin in value):
            raise ValueError("a wildcard origin is not allowed")
        return value

    @classmethod
    def from_environment(cls) -> "SecuritySettings":
        """
        @method SecuritySettings.from_environment
        @story US-SEC01-020, US-SEC01-022
        Step 1: read typed values from the environment only (rule B12); no default secret or password;
        CORS origins are a list, never `*`.
        """
        return cls()
