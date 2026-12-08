"""
@file     tests/security/helpers/route_inventory_helper.py
@module   Access control
@description
  RouteInventoryHelper, TestRouteInventory, TestFailClosed.
  In plain words: RouteInventoryHelper, TestRouteInventory, TestFailClosed. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/helpers/route_inventory_helper.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-001, US-SEC01-001
@subtask  ST-SEC01-001-BE-10
"""

class RouteInventoryHelper:
    """
    @class RouteInventoryHelper
    @story US-SEC01-001, US-SEC01-001
    @subtask ST-SEC01-001-BE-10
    @owasp A01 AC-SEC-PLT-01
    In plain words: RouteInventoryHelper, TestRouteInventory, TestFailClosed.
    @dependencies none
    Class RTM: US-SEC01-001, US-SEC01-001 | ST-SEC01-001-BE-10 | no contract | A01 AC-SEC-PLT-01
    """

    def list_routes(self, app):
        """
        @method RouteInventoryHelper.list_routes
        @story US-SEC01-001, US-SEC01-001
        """
        # TODO: Route inventory test fails when a route has no guard and is not public
        raise NotImplementedError

class TestRouteInventory:
    """
    @class TestRouteInventory
    @story US-SEC01-001, US-SEC01-001
    @subtask ST-SEC01-001-BE-10
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_tc_sec01_001_s01(self):
        """
        @tc TC-SEC01-001-S01
        @story US-SEC01-001, US-SEC01-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_tc_sec01_001_s02(self):
        """
        @tc TC-SEC01-001-S02
        @story US-SEC01-001, US-SEC01-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

