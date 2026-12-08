"""
@file     tests/security/multi_step_actions_register.py
@module   Input handling
@description
  (each epic registers its multi-write actions).
  In plain words: (each epic registers its multi-write actions). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/multi_step_actions_register.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-010
@subtask  ST-SEC01-010-BE-06
"""

class MultiStepActionRegister:
    """
    @class MultiStepActionRegister
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-06
    In plain words: (each epic registers its multi-write actions).
    @dependencies none
    Class RTM: US-SEC01-010 | ST-SEC01-010-BE-06 | no contract
    """

    def add(self, name, steps):
        """
        @method MultiStepActionRegister.add
        @story US-SEC01-010
        """
        # TODO: steps of MultiStepActionRegister.add as the LLD slice describes them
        raise NotImplementedError

class TestIdempotency:
    """
    @class TestIdempotency
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-06
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_tc_sec01_010_s01(self):
        """
        @tc TC-SEC01-010-S01
        @story US-SEC01-010
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_tc_sec01_010_s02(self):
        """
        @tc TC-SEC01-010-S02
        @story US-SEC01-010
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

