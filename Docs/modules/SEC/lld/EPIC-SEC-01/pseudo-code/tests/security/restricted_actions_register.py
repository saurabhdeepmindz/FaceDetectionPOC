"""
@file     tests/security/restricted_actions_register.py
@module   Access control
@description
  (each screen epic registers its actions, B-16).
  In plain words: (each screen epic registers its actions, B-16). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/restricted_actions_register.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-003
@subtask  ST-SEC01-003-BE-04
"""

class RestrictedActionRegister:
    """
    @class RestrictedActionRegister
    @story US-SEC01-003
    @subtask ST-SEC01-003-BE-04
    In plain words: (each screen epic registers its actions, B-16).
    @dependencies none
    Class RTM: US-SEC01-003 | ST-SEC01-003-BE-04 | no contract
    """

    def add(self, route, method, forbidden_roles):
        """
        @method RestrictedActionRegister.add
        @story US-SEC01-003
        """
        # TODO: steps of RestrictedActionRegister.add as the LLD slice describes them
        raise NotImplementedError

    def test_direct_call_refused(self, action, role):
        """
        @method RestrictedActionRegister.test_direct_call_refused
        @story US-SEC01-003
        """
        # TODO: steps of RestrictedActionRegister.test_direct_call_refused as the LLD slice describes them
        raise NotImplementedError

class TestRoleDirectCalls:
    """
    @class TestRoleDirectCalls
    @story US-SEC01-003
    @subtask ST-SEC01-003-BE-04
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_tc_sec01_003_s01(self):
        """
        @tc TC-SEC01-003-S01
        @story US-SEC01-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

