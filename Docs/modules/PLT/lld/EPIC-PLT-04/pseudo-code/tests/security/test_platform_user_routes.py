"""
@file     tests/security/test_platform_user_routes.py
@module   Platform security
@description
  .test_concurrent_demotion_keeps_one; .test_rule_error_refuses; .test_removed_session_refused; .test_role_input_refused.
  In plain words: .test_concurrent_demotion_keeps_one; .test_rule_error_refuses; .test_removed_session_refused; .test_role_input_refused. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-04
@lld-file docs/modules/PLT/lld/EPIC-PLT-04/LLD-EPIC-PLT-04-platform-administrators-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-04/pseudo-code/tests/security/test_platform_user_routes.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT04-016
@subtask  ST-PLT04-016-IN-01
@contract C-PLT04-02
"""

class TestPlatformUserRoutes:
    """
    @class TestPlatformUserRoutes
    @story US-PLT04-016
    @subtask ST-PLT04-016-IN-01
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_non_super_admin_refused_and_audited(self):
        """
        @tc TC-PLT04-016-S01
        @story US-PLT04-016
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

