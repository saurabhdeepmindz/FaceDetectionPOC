"""
@file     tests/security/test_limit_fail_closed.py
@module   Error handling
@description
  Limits test pack: one tenant's overload and a failed counter never open the door.
  In plain words: Limits test pack: one tenant's overload and a failed counter never open the door. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@lld-file docs/modules/PLT/lld/EPIC-PLT-02/LLD-EPIC-PLT-02-limits-and-features-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-02/pseudo-code/tests/security/test_limit_fail_closed.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT02-012
@subtask  ST-PLT02-012-IN-02
"""

class TestLimitFailClosed:
    """
    @class TestLimitFailClosed
    @story US-PLT02-012
    @subtask ST-PLT02-012-IN-02
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_counter_store_down_refuses(self):
        """
        @tc TC-PLT02-012-S02
        @story US-PLT02-012
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_permission_lookup_error_refuses(self):
        """
        @tc TC-PLT02-012-S02
        @story US-PLT02-012
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

