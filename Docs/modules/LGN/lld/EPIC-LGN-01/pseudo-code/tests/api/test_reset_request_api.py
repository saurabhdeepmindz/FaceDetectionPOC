"""
@file     tests/api/test_reset_request_api.py
@module   Configuration and delivery
@description
  Person asks for an administrator-approved reset of the password or the app.
  In plain words: Person asks for an administrator-approved reset of the password or the app. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/api/test_reset_request_api.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-010
@subtask  ST-LGN01-010-BE-07
@contract C-LGN01-10
"""

class TestResetRequestApi:
    """
    @class TestResetRequestApi
    @story US-LGN01-010
    @subtask ST-LGN01-010-BE-07
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_known_and_unknown_same_202(self):
        """
        @tc TC-LGN01-010-P01
        @story US-LGN01-010
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_newer_request_replaces_older(self):
        """
        @tc TC-LGN01-010-P02
        @story US-LGN01-010
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_locked_person_may_ask(self):
        """
        @tc TC-LGN01-010-P01
        @story US-LGN01-010
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_rate_limit_429(self):
        """
        @tc TC-LGN01-010-P02
        @story US-LGN01-010
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_bad_username_400(self):
        """
        @tc TC-LGN01-010-P01
        @story US-LGN01-010
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_kind_recorded(self):
        """
        @tc TC-LGN01-010-P02
        @story US-LGN01-010
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_no_mail_to_typed_address(self):
        """
        @tc TC-LGN01-010-P01
        @story US-LGN01-010
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

