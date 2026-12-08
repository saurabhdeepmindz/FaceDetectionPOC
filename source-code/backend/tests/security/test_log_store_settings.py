"""
@file     tests/security/test_log_store_settings.py
@module   Audit and logging
@description
  one log store, write-only role named, kept 90 days; checked on the settings.
  In plain words: one log store, write-only role named, kept 90 days; checked on the settings.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_log_store_settings.py
@lld-synced v0.1
@status   built
@story    US-SEC01-019
@subtask  ST-SEC01-019-BE-05
"""
from types import SimpleNamespace

from config.security_settings import SecuritySettings

MIN_RETENTION_DAYS = 90


class LogStoreSettingsCheck:
    """
    @class LogStoreSettingsCheck
    @story US-SEC01-019
    @subtask ST-SEC01-019-BE-05
    @owasp A09 AC-SEC-PLT-50
    In plain words: checks that logs go to one store, through a write-only role, and are kept 3 months.
    @dependencies none
    Class RTM: US-SEC01-019 | ST-SEC01-019-BE-05 | no contract | A09 AC-SEC-PLT-50
    """

    def verify(self, settings: object) -> list[str]:
        """
        @method LogStoreSettingsCheck.verify
        @story US-SEC01-019
        Reads `log_sink_name`, `log_write_only_role` and `log_retention_days`; returns the problems found.
        """
        problems: list[str] = []
        sink = getattr(settings, "log_sink_name", None)
        if not isinstance(sink, str) or not sink.strip() or "," in sink:
            problems.append("logs must go to exactly one named sink")
        if not getattr(settings, "log_write_only_role", None):
            problems.append("the write-only role of the log store is not named")
        days = getattr(settings, "log_retention_days", 0)
        if not isinstance(days, int) or days < MIN_RETENTION_DAYS:
            problems.append(f"logs must be kept at least {MIN_RETENTION_DAYS} days")
        return problems


def _settings(**changes):
    values = {"log_sink_name": "central-log-store", "log_write_only_role": "log-writer", "log_retention_days": 90}
    return SimpleNamespace(**{**values, **changes})


class TestLogStoreSettings:
    """
    @class TestLogStoreSettings
    @story US-SEC01-019
    @subtask ST-SEC01-019-BE-05
    In plain words: the log store settings name one store, a write-only role and 90 days.
    """

    def test_one_write_only_store_kept_three_months(self):
        """
        @tc TC-SEC01-019-S02
        @story US-SEC01-019
        @ac AC-SEC01-019-02
        In plain words: a good set of settings passes, and the real default retention is 90 days.
        """
        assert LogStoreSettingsCheck().verify(_settings()) == []
        assert SecuritySettings().log_retention_days >= MIN_RETENTION_DAYS

    def test_short_retention_is_reported(self):
        """
        @tc TC-SEC01-019-S02
        @story US-SEC01-019
        @ac AC-SEC01-019-02
        In plain words: keeping logs fewer than 90 days fails the check.
        """
        assert LogStoreSettingsCheck().verify(_settings(log_retention_days=30)) == ["logs must be kept at least 90 days"]

    def test_missing_write_only_role_is_reported(self):
        """
        @tc TC-SEC01-019-S02
        @story US-SEC01-019
        @ac AC-SEC01-019-02
        In plain words: settings that do not name the write-only role fail the check.
        """
        assert LogStoreSettingsCheck().verify(_settings(log_write_only_role="")) == [
            "the write-only role of the log store is not named"
        ]

    def test_two_sinks_are_reported(self):
        """
        @tc TC-SEC01-019-S02
        @story US-SEC01-019
        @ac AC-SEC01-019-02
        In plain words: logs sent to more than one store fail the check.
        """
        problems = LogStoreSettingsCheck().verify(_settings(log_sink_name="one,two"))
        assert problems == ["logs must go to exactly one named sink"]
