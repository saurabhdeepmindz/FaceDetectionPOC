"""
@file     tests/security/route_inventory_util.py
@module   Access control
@description
  RouteInventory collect; unguarded; without_refusal_test. Reads the OpenAPI file of both apps.
  In plain words: RouteInventory collect; unguarded; without_refusal_test. Reads the OpenAPI file of both apps. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/tests/security/route_inventory_util.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-018
@subtask  ST-API09-018-IN-01
@contract C-API09-01
"""

class RouteInventory:
    """
    @class RouteInventory
    @story US-API09-018
    @subtask ST-API09-018-IN-01
    @contract C-API09-01
    @owasp A01 AC-SEC-API-09-18
    In plain words: part of RouteInventory collect; unguarded; without_refusal_test. Reads the OpenAPI file of both apps.
    @dependencies none
    Class RTM: US-API09-018 | ST-API09-018-IN-01 | C-API09-01 | A01 AC-SEC-API-09-18
    """

    def run(self):
        """
        @method RouteInventory.run
        @story US-API09-018
        """
        # TODO: Every route other than the written public list has a guard and a refusal test
        raise NotImplementedError

class TestRouteInventoryUtil:
    """
    @class TestRouteInventoryUtil
    @story US-API09-018
    @subtask ST-API09-018-IN-01
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_tc_api09_018_s01(self):
        """
        @tc TC-API09-018-S01
        @story US-API09-018
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

