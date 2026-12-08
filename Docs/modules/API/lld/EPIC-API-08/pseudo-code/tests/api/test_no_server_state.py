"""
@file     tests/api/test_no_server_state.py
@module   Error handling
@description
  test_second_instance_serves_without_new_sign_in. Static scan for module-level mutable state plus a two-instance request test.
  In plain words: test_second_instance_serves_without_new_sign_in. Static scan for module-level mutable state plus a two-instance request test. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/tests/api/test_no_server_state.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-006
@subtask  ST-API08-006-BE-02
"""

class TestNoServerState:
    """
    @class TestNoServerState
    @story US-API08-006
    @subtask ST-API08-006-BE-02
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_no_module_level_user_state(self):
        """
        @tc TC-API08-006-P01
        @story US-API08-006
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

