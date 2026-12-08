"""
@file     tests/api/test_reset_approve_api.py
@module   Configuration and delivery
@description
  Named approver approves a reset and the one-time link is sent.
  In plain words: Named approver approves a reset and the one-time link is sent. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/api/test_reset_approve_api.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-011
@subtask  ST-LGN01-011-BE-06
@contract C-LGN01-11
"""

class TestResetApproveApi:
    """
    @class TestResetApproveApi
    @story US-LGN01-011
    @subtask ST-LGN01-011-BE-06
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_named_approver_ok(self):
        """
        @tc TC-LGN01-011-S01
        @story US-LGN01-011
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_other_tenant_admin_403_and_logged(self):
        """
        @tc TC-LGN01-011-S02
        @story US-LGN01-011
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_support_and_viewer_403(self):
        """
        @tc TC-LGN01-011-S01
        @story US-LGN01-011
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_double_send_one_link(self):
        """
        @tc TC-LGN01-011-S02
        @story US-LGN01-011
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_replaced_request_409(self):
        """
        @tc TC-LGN01-011-S01
        @story US-LGN01-011
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_unknown_request_404(self):
        """
        @tc TC-LGN01-011-S02
        @story US-LGN01-011
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_mail_down_503_request_stays_open(self):
        """
        @tc TC-LGN01-011-S01
        @story US-LGN01-011
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_rollback_link_and_state(self):
        """
        @tc TC-LGN01-011-S02
        @story US-LGN01-011
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

