"""
@file     tests/security/test_forced_errors.py
@module   Error handling
@description
  forced error in guard, schema, rule, repository, dependency.
  In plain words: forced error in guard, schema, rule, repository, dependency. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_forced_errors.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-026
@subtask  ST-SEC01-026-BE-06
"""

class TestForcedErrors:
    """
    @class TestForcedErrors
    @story US-SEC01-026
    @subtask ST-SEC01-026-BE-06
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_no_stack_query_path_or_library_name(self, layer):
        """
        @tc TC-SEC01-026-S01
        @story US-SEC01-026
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

