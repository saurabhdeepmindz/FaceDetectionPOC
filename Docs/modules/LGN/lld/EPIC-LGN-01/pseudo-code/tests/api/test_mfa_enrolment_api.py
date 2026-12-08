"""
@file     tests/api/test_mfa_enrolment_api.py
@module   Audit and logging
@description
  Person registers the authenticator app and the first code signs them in.
  In plain words: Person registers the authenticator app and the first code signs them in. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/api/test_mfa_enrolment_api.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-009
@subtask  ST-LGN01-009-BE-06
@contract C-LGN01-08, C-LGN01-09
"""

class TestMfaEnrolmentApi:
    """
    @class TestMfaEnrolmentApi
    @story US-LGN01-009
    @subtask ST-LGN01-009-BE-06
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_setup_gives_secret_once(self):
        """
        @tc TC-LGN01-009-P01
        @story US-LGN01-009
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_reload_makes_new_secret(self):
        """
        @tc TC-LGN01-009-P01
        @story US-LGN01-009
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_right_first_code_signs_in(self):
        """
        @tc TC-LGN01-009-P01
        @story US-LGN01-009
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_wrong_code_stays(self):
        """
        @tc TC-LGN01-009-P01
        @story US-LGN01-009
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_old_app_ends(self):
        """
        @tc TC-LGN01-009-P01
        @story US-LGN01-009
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_secret_not_in_log_or_address(self):
        """
        @tc TC-LGN01-009-P01
        @story US-LGN01-009
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_flow_expired_410(self):
        """
        @tc TC-LGN01-009-P01
        @story US-LGN01-009
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_rollback_factor_and_session(self):
        """
        @tc TC-LGN01-009-P01
        @story US-LGN01-009
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

