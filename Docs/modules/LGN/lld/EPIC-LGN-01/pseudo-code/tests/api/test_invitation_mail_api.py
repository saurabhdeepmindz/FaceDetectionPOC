"""
@file     tests/api/test_invitation_mail_api.py
@module   Error handling
@description
  Invitation and reset e-mails go only to the address on the account.
  In plain words: Invitation and reset e-mails go only to the address on the account. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/api/test_invitation_mail_api.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-012
@subtask  ST-LGN01-012-BE-07
"""

class TestInvitationMailApi:
    """
    @class TestInvitationMailApi
    @story US-LGN01-012
    @subtask ST-LGN01-012-BE-07
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_goes_only_to_account_address(self):
        """
        @tc TC-LGN01-012-S01
        @story US-LGN01-012
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_typed_address_never_used(self):
        """
        @tc TC-LGN01-012-S01
        @story US-LGN01-012
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_no_secret_in_body(self):
        """
        @tc TC-LGN01-012-S01
        @story US-LGN01-012
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_line_breaks_removed(self):
        """
        @tc TC-LGN01-012-S01
        @story US-LGN01-012
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_slow_mail_standard_answer(self):
        """
        @tc TC-LGN01-012-S01
        @story US-LGN01-012
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_retries_stop(self):
        """
        @tc TC-LGN01-012-S01
        @story US-LGN01-012
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_dev_adapter_refused_in_production(self):
        """
        @tc TC-LGN01-012-S01
        @story US-LGN01-012
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

