"""
@file     apps/recognition_api/runtime/runtime_profile.py
@module   Platform runtime
@description
  Decides, from the settings only, whether the service may start and with which parts (real or stand-in).
  In plain words: stand-ins are allowed only outside production and only when PIPELINE_STAND_INS is on. In production the
  service refuses to start with stand-ins, or without a database URL or a Redis URL; every reason is listed in one message.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none (item 3 wiring; change-list item 89, HLD WV-51)
@lld-synced v0.1
@status   built
@story    US-API01-011
@subtask  ST-API01-011-BE-06
"""
from dataclasses import dataclass

from config.security_settings import SecuritySettings


class StartupRefused(RuntimeError):
    """The service must not start; the message lists every reason."""

    def __init__(self, reasons: list[str]) -> None:
        self.reasons = reasons
        super().__init__("start-up refused: " + "; ".join(reasons))


@dataclass(frozen=True)
class RuntimeProfile:
    """
    @class RuntimeProfile
    @story US-API01-011
    @subtask ST-API01-011-BE-06
    In plain words: `from_settings(settings)` returns the profile or raises StartupRefused. `stand_ins` says which wiring to install.
    @dependencies SecuritySettings
    Class RTM: US-API01-011 | ST-API01-011-BE-06 | no contract
    """

    environment: str
    stand_ins: bool
    database: bool
    redis: bool

    @classmethod
    def from_settings(cls, settings: SecuritySettings) -> "RuntimeProfile":
        production = settings.environment == "production"
        has_db, has_redis = settings.database_url is not None, settings.redis_url is not None
        reasons: list[str] = []
        if production and settings.pipeline_stand_ins:
            reasons.append("PIPELINE_STAND_INS is on in production; stand-in parts are never allowed there")
        if production and not has_db:
            reasons.append("DATABASE_URL is missing in production")
        if production and not has_redis:
            reasons.append("REDIS_URL is missing in production")
        if production and settings.audit_hmac_key is None:
            reasons.append("AUDIT_HMAC_KEY is missing in production")
        if reasons:
            raise StartupRefused(reasons)
        return cls(settings.environment, settings.pipeline_stand_ins, has_db, has_redis)
