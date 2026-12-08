"""
@file     config/log_settings.py
@module   Audit and logging
@description
  Typed settings of the log store: the one sink name, the write-only role and the retention days.
  In plain words: names where logs go and who may write there; read by LogStoreSettingsCheck.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/config/log_settings.py
@lld-synced v0.1
@status   built
@story    US-SEC01-019, US-SEC01-018
@subtask  ST-SEC01-019-BE-03
"""
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

from config.security_settings import SecuritySettings

DEFAULT_RETENTION_DAYS = SecuritySettings.model_fields["log_retention_days"].default


class LogSettings(BaseSettings):
    """
    @class LogSettings
    @story US-SEC01-019, US-SEC01-018
    @subtask ST-SEC01-019-BE-03
    In plain words: sink name, write-only role and retention days; no value is a secret.
    @dependencies pydantic-settings, SecuritySettings
    Class RTM: US-SEC01-019, US-SEC01-018 | ST-SEC01-019-BE-03 | no contract
    """

    model_config = SettingsConfigDict(env_file=None, extra="ignore", case_sensitive=False, frozen=True)

    log_sink_name: str | None = None
    log_write_only_role: str | None = None
    log_retention_days: int = Field(default=DEFAULT_RETENTION_DAYS, ge=1)

    @classmethod
    def from_environment(cls) -> "LogSettings":
        """
        @method LogSettings.from_environment
        @story US-SEC01-019
        Reads LOG_SINK_NAME, LOG_WRITE_ONLY_ROLE and LOG_RETENTION_DAYS from the environment only.
        The sink and the role have no default, so a missing one is reported by LogStoreSettingsCheck.
        """
        return cls()
