"""
@file     tests/security/test_route_inventory_admin_api.py
@module   Session and credentials
@description
  Server refuses every protected request without a session, and any check that fails.
  In plain words: Server refuses every protected request without a session, and any check that fails. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/security/test_route_inventory_admin_api.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-013
@subtask  ST-LGN01-013-BE-04
"""

class TestRouteInventoryAdminApi:
    """
    @class TestRouteInventoryAdminApi
    @story US-LGN01-013
    @subtask ST-LGN01-013-BE-04
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_every_route_guarded_or_listed(self):
        """
        @tc TC-LGN01-013-S01
        @story US-LGN01-013
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_unlisted_route_fails_build(self):
        """
        @tc TC-LGN01-013-S02
        @story US-LGN01-013
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_step_one_only_refused(self):
        """
        @tc TC-LGN01-013-S01
        @story US-LGN01-013
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_session_store_down_refused(self):
        """
        @tc TC-LGN01-013-S02
        @story US-LGN01-013
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_permission_error_refused(self):
        """
        @tc TC-LGN01-013-S01
        @story US-LGN01-013
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

