"""
@file     tests/security/test_policy_dependencies.py
@module   Audit and logging
@description
  PolicyDependencyAuditTest.
  In plain words: PolicyDependencyAuditTest. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@lld-file docs/modules/TEN/lld/EPIC-TEN-06/LLD-EPIC-TEN-06-match-strictness-and-policy-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-06/pseudo-code/tests/security/test_policy_dependencies.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN06-014
@subtask  ST-TEN06-014-IN-02
"""

class PolicyDependencyAuditTest:
    """
    @class PolicyDependencyAuditTest
    @story US-TEN06-014
    @subtask ST-TEN06-014-IN-02
    @owasp A06 AC-SEC-TEN-13-11
    In plain words: part of PolicyDependencyAuditTest.
    @dependencies none
    Class RTM: US-TEN06-014 | ST-TEN06-014-IN-02 | no contract | A06 AC-SEC-TEN-13-11
    """

    def test_no_new_library(self):
        """
        @method PolicyDependencyAuditTest.test_no_new_library
        @story US-TEN06-014
        """
        # TODO: No library added by this epic; dependency audit stops the build on a critical finding with a fix
        raise NotImplementedError

class TestPolicyDependencies:
    """
    @class TestPolicyDependencies
    @story US-TEN06-014
    @subtask ST-TEN06-014-IN-02
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_tc_ten06_014_s04(self):
        """
        @tc TC-TEN06-014-S04
        @story US-TEN06-014
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

