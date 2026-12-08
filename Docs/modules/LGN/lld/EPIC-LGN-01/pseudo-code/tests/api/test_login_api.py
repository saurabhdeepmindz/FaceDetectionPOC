"""
@file     tests/api/test_login_api.py
@module   Access control
@description
  Administrator's username and password are checked (step 1).
  In plain words: Administrator's username and password are checked (step 1). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/api/test_login_api.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-13
@contract C-LGN01-01
"""

class TestLoginApi:
    """
    @class TestLoginApi
    @story US-LGN01-001
    @subtask ST-LGN01-001-BE-13
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_right_pair_gives_step_one_only(self):
        """
        @tc TC-LGN01-001-P01
        @story US-LGN01-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_wrong_pair_one_answer(self):
        """
        @tc TC-LGN01-001-P01
        @story US-LGN01-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_unknown_user_same_answer(self):
        """
        @tc TC-LGN01-001-P01
        @story US-LGN01-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_rate_limit_429(self):
        """
        @tc TC-LGN01-001-P01
        @story US-LGN01-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_bad_type_400(self):
        """
        @tc TC-LGN01-001-P01
        @story US-LGN01-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_hostile_text_plain(self):
        """
        @tc TC-LGN01-001-P01
        @story US-LGN01-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_no_session_after_step_one(self):
        """
        @tc TC-LGN01-001-P01
        @story US-LGN01-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

