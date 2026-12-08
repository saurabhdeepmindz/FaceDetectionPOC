"""
@file     tests/api/test_refresh_logout_api.py
@module   Session and credentials
@description
  Session is refreshed, ended after idle time and ended at sign-out.
  In plain words: Session is refreshed, ended after idle time and ended at sign-out. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/api/test_refresh_logout_api.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-004
@subtask  ST-LGN01-004-BE-04
@contract C-LGN01-04, C-LGN01-05
"""

class TestRefreshLogoutApi:
    """
    @class TestRefreshLogoutApi
    @story US-LGN01-004
    @subtask ST-LGN01-004-BE-04
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_refresh_replaces_value(self):
        """
        @tc TC-LGN01-004-P01
        @story US-LGN01-004
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_old_refresh_value_ends_session(self):
        """
        @tc TC-LGN01-004-P01
        @story US-LGN01-004
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_idle_401_with_minutes(self):
        """
        @tc TC-LGN01-004-P01
        @story US-LGN01-004
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_logout_ends_server_side(self):
        """
        @tc TC-LGN01-004-P01
        @story US-LGN01-004
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_call_after_logout_refused(self):
        """
        @tc TC-LGN01-004-P01
        @story US-LGN01-004
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_locked_meanwhile_401(self):
        """
        @tc TC-LGN01-004-P01
        @story US-LGN01-004
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_offboarded_tenant_403(self):
        """
        @tc TC-LGN01-004-P01
        @story US-LGN01-004
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_store_down_refused(self):
        """
        @tc TC-LGN01-004-P01
        @story US-LGN01-004
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

