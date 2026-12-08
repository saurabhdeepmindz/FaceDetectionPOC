"""
@file     tests/api/test_lock_unlock_api.py
@module   Input handling
@description
  Account is locked after five wrong attempts and unlocked only by an administrator.
  In plain words: Account is locked after five wrong attempts and unlocked only by an administrator. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/api/test_lock_unlock_api.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-003
@subtask  ST-LGN01-003-BE-10
@contract C-LGN01-03
"""

class TestLockUnlockApi:
    """
    @class TestLockUnlockApi
    @story US-LGN01-003
    @subtask ST-LGN01-003-BE-10
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_fifth_wrong_attempt_locks(self):
        """
        @tc TC-LGN01-003-P01
        @story US-LGN01-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_passwords_and_codes_count_together(self):
        """
        @tc TC-LGN01-003-P02
        @story US-LGN01-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_right_pair_refused_while_locked(self):
        """
        @tc TC-LGN01-003-P03
        @story US-LGN01-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_unlock_by_named_approver(self):
        """
        @tc TC-LGN01-003-P01
        @story US-LGN01-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_unlock_by_other_tenant_403(self):
        """
        @tc TC-LGN01-003-P02
        @story US-LGN01-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_support_and_viewer_403(self):
        """
        @tc TC-LGN01-003-P03
        @story US-LGN01-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_second_unlock_no_change(self):
        """
        @tc TC-LGN01-003-P01
        @story US-LGN01-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_success_resets_counter(self):
        """
        @tc TC-LGN01-003-P02
        @story US-LGN01-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_rollback_counter_and_state(self):
        """
        @tc TC-LGN01-003-P03
        @story US-LGN01-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

