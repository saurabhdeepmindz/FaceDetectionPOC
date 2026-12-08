"""
@file     tests/api/test_invitation_api.py
@module   Input handling
@description
  First administrator's invitation is sent and can be sent again.
  In plain words: First administrator's invitation is sent and can be sent again. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/tests/api/test_invitation_api.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT01-003
@subtask  ST-PLT01-003-BE-06
@contract C-PLT01-06
"""

class TestInvitationApi:
    """
    @class TestInvitationApi
    @story US-PLT01-003
    @subtask ST-PLT01-003-BE-06
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_invitation_sent_flag(self):
        """
        @tc TC-PLT01-003-P01
        @story US-PLT01-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_not_sent_still_201(self):
        """
        @tc TC-PLT01-003-P01
        @story US-PLT01-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_resend_cancels_old_link(self):
        """
        @tc TC-PLT01-003-P01
        @story US-PLT01-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_resend_after_accept_409(self):
        """
        @tc TC-PLT01-003-P01
        @story US-PLT01-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_mail_down_clear_result(self):
        """
        @tc TC-PLT01-003-P01
        @story US-PLT01-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

