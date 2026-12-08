"""
@file     tests/security/test_alert_rules.py
@module   Audit and logging
@description
  rules exist with owner and threshold;  one sink, write-only role named, 90 days.
  In plain words: rules exist with owner and threshold;  one sink, write-only role named, 90 days. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_alert_rules.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-019
@subtask  ST-SEC01-019-BE-05
"""

class AlertRulesCheck:
    """
    @class AlertRulesCheck
    @story US-SEC01-019
    @subtask ST-SEC01-019-BE-05
    @owasp A09 AC-SEC-PLT-49
    In plain words: part of rules exist with owner and threshold;  one sink, write-only role named, 90 days.
    @dependencies none
    Class RTM: US-SEC01-019 | ST-SEC01-019-BE-05 | no contract | A09 AC-SEC-PLT-49
    """

    def verify(self, rules_path):
        """
        @method AlertRulesCheck.verify
        @story US-SEC01-019
        """
        # TODO: Alert rules exist with an owner and a threshold
        raise NotImplementedError

class LogStoreSettingsCheck:
    """
    @class LogStoreSettingsCheck
    @story US-SEC01-019
    @subtask ST-SEC01-019-BE-05
    @owasp A09 AC-SEC-PLT-50
    In plain words: part of rules exist with owner and threshold;  one sink, write-only role named, 90 days.
    @dependencies none
    Class RTM: US-SEC01-019 | ST-SEC01-019-BE-05 | no contract | A09 AC-SEC-PLT-50
    """

    def run(self):
        """
        @method LogStoreSettingsCheck.run
        @story US-SEC01-019
        """
        # TODO: One write-only log store, 3 months kept
        raise NotImplementedError

class TestAlertRules:
    """
    @class TestAlertRules
    @story US-SEC01-019
    @subtask ST-SEC01-019-BE-05
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_tc_sec01_019_s01(self):
        """
        @tc TC-SEC01-019-S01
        @story US-SEC01-019
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_tc_sec01_019_s02(self):
        """
        @tc TC-SEC01-019-S02
        @story US-SEC01-019
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

