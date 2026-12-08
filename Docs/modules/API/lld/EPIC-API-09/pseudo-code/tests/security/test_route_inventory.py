"""
@file     tests/security/test_route_inventory.py
@module   Access control
@description
  Security test run and route inventory.
  In plain words: Security test run and route inventory. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/tests/security/test_route_inventory.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-018
@subtask  ST-API09-018-IN-03
@contract C-API09-01
"""

class TestRouteInventory:
    """
    @class TestRouteInventory
    @story US-API09-018
    @subtask ST-API09-018-IN-03
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_every_non_public_route_has_a_guard_and_a_refusal_test(self):
        """
        @tc TC-API09-018-S01
        @story US-API09-018
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

