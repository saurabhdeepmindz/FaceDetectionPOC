"""
@file     tests/security/test_row_level_safety_net.py
@module   Input handling
@description
  Tenants are kept apart on every call.
  In plain words: Tenants are kept apart on every call. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/tests/security/test_row_level_safety_net.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-002
@subtask  ST-API08-002-BE-04
"""

class TestRowLevelSafetyNet:
    """
    @class TestRowLevelSafetyNet
    @story US-API08-002
    @subtask ST-API08-002-BE-04
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_unfiltered_query_returns_no_foreign_row(self):
        """
        @tc TC-API08-002-S01
        @story US-API08-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

