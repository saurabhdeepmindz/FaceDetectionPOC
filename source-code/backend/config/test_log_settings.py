"""
@file     config/test_log_settings.py
@module   Audit and logging
@description
  Tests of LogSettings.
  In plain words: the log store settings come from the environment, agree with SecuritySettings and satisfy the check.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/config/log_settings.py
@lld-synced v0.1
@status   built
@story    US-SEC01-019
@subtask  ST-SEC01-019-BE-03
"""
import pytest

from config.log_settings import LogSettings
from config.security_settings import SecuritySettings
from tests.security.test_log_store_settings import LogStoreSettingsCheck


@pytest.fixture(autouse=True)
def clean_environment(monkeypatch, tmp_path):
    """Empty environment and folder for each test."""
    for name in ("LOG_SINK_NAME", "LOG_WRITE_ONLY_ROLE", "LOG_RETENTION_DAYS"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.chdir(tmp_path)


class TestLogSettings:
    """
    @class TestLogSettings
    @story US-SEC01-019
    @subtask ST-SEC01-019-BE-03
    In plain words: the tests of LogSettings.
    """

    def test_unset_sink_and_role_are_reported(self):
        """
        @story US-SEC01-019
        In plain words: with nothing set, the check names the missing sink and role (no silent default).
        """
        problems = LogStoreSettingsCheck().verify(LogSettings.from_environment())
        assert problems == ["logs must go to exactly one named sink", "the write-only role of the log store is not named"]

    def test_environment_values_pass_the_check(self, monkeypatch):
        """
        @story US-SEC01-019
        In plain words: a named sink and role pass; retention agrees with SecuritySettings by default.
        """
        monkeypatch.setenv("LOG_SINK_NAME", "central-log-store")
        monkeypatch.setenv("LOG_WRITE_ONLY_ROLE", "log-writer")
        settings = LogSettings.from_environment()
        assert LogStoreSettingsCheck().verify(settings) == []
        assert settings.log_retention_days == SecuritySettings().log_retention_days

    def test_settings_are_frozen(self):
        """
        @story US-SEC01-019
        In plain words: a setting cannot be changed after it is read.
        """
        with pytest.raises(ValueError):
            LogSettings().log_sink_name = "other"
