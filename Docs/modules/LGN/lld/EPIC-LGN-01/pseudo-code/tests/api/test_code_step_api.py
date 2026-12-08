"""
@file     tests/api/test_code_step_api.py
@module   Access control
@description
  Administrator's six-digit code is checked and the session is issued (step 2).
  In plain words: Administrator's six-digit code is checked and the session is issued (step 2). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/api/test_code_step_api.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-16
@contract C-LGN01-02
"""

class TestCodeStepApi:
    """
    @class TestCodeStepApi
    @story US-LGN01-002
    @subtask ST-LGN01-002-BE-16
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_right_code_issues_session(self):
        """
        @tc TC-LGN01-002-P01
        @story US-LGN01-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_wrong_code_own_message(self):
        """
        @tc TC-LGN01-002-P02
        @story US-LGN01-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_no_step_one_401(self):
        """
        @tc TC-LGN01-002-P01
        @story US-LGN01-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_used_code_refused(self):
        """
        @tc TC-LGN01-002-P02
        @story US-LGN01-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_locked_refused_with_right_code(self):
        """
        @tc TC-LGN01-002-P01
        @story US-LGN01-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_new_session_replaces_old(self):
        """
        @tc TC-LGN01-002-P02
        @story US-LGN01-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_return_to_outside_console_ignored(self):
        """
        @tc TC-LGN01-002-P01
        @story US-LGN01-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_cookie_flags(self):
        """
        @tc TC-LGN01-002-P02
        @story US-LGN01-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_bad_code_400(self):
        """
        @tc TC-LGN01-002-P01
        @story US-LGN01-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

