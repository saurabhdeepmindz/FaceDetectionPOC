"""
@file     tests/security/test_auth_audit.py
@module   Error handling
@description
  Sign-in, lock, reset and registration events are recorded and failed sign-ins raise an alert.
  In plain words: Sign-in, lock, reset and registration events are recorded and failed sign-ins raise an alert. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/security/test_auth_audit.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-006
@subtask  ST-LGN01-006-BE-07
"""

class TestAuthAudit:
    """
    @class TestAuthAudit
    @story US-LGN01-006
    @subtask ST-LGN01-006-BE-07
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_each_event_has_who_what_when_result(self):
        """
        @tc TC-LGN01-006-S01
        @story US-LGN01-006
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_no_secret_in_entry(self):
        """
        @tc TC-LGN01-006-S02
        @story US-LGN01-006
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_past_entry_cannot_change(self):
        """
        @tc TC-LGN01-006-S01
        @story US-LGN01-006
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_audit_failure_refuses(self):
        """
        @tc TC-LGN01-006-S02
        @story US-LGN01-006
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_alert_fires_over_threshold(self):
        """
        @tc TC-LGN01-006-S01
        @story US-LGN01-006
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

