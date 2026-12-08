"""
@file     tests/api/test_set_password_api.py
@module   Audit and logging
@description
  Person sets a new password from an invitation or an approved reset.
  In plain words: Person sets a new password from an invitation or an approved reset. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/api/test_set_password_api.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-008
@subtask  ST-LGN01-008-BE-11
@contract C-LGN01-07
"""

class TestSetPasswordApi:
    """
    @class TestSetPasswordApi
    @story US-LGN01-008
    @subtask ST-LGN01-008-BE-11
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_set_password_ok(self):
        """
        @tc TC-LGN01-008-P01
        @story US-LGN01-008
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_short_password_422(self):
        """
        @tc TC-LGN01-008-P02
        @story US-LGN01-008
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_no_digit_422(self):
        """
        @tc TC-LGN01-008-P01
        @story US-LGN01-008
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_last_five_422(self):
        """
        @tc TC-LGN01-008-P02
        @story US-LGN01-008
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_common_password_422(self):
        """
        @tc TC-LGN01-008-P01
        @story US-LGN01-008
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_old_password_stays_on_refusal(self):
        """
        @tc TC-LGN01-008-P02
        @story US-LGN01-008
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_reset_ends_old_password(self):
        """
        @tc TC-LGN01-008-P01
        @story US-LGN01-008
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_response_no_store_and_no_value(self):
        """
        @tc TC-LGN01-008-P02
        @story US-LGN01-008
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_rollback_hash_history_link(self):
        """
        @tc TC-LGN01-008-P01
        @story US-LGN01-008
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_bad_length_400(self):
        """
        @tc TC-LGN01-008-P02
        @story US-LGN01-008
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

