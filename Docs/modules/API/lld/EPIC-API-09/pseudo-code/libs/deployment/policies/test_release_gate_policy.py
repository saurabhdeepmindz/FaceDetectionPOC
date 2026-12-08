"""
@file     libs/deployment/policies/test_release_gate_policy.py
@module   Access control
@description
  Release security gates.
  In plain words: Release security gates. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/libs/deployment/policies/test_release_gate_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-012
@subtask  ST-API09-012-BE-05
"""

class TestReleaseGatePolicy:
    """
    @class TestReleaseGatePolicy
    @story US-API09-012
    @subtask ST-API09-012-BE-05
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_critical_with_fix_stops(self):
        """
        @tc TC-API09-012-J01
        @story US-API09-012
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_missing_report_stops(self):
        """
        @tc TC-API09-012-J01
        @story US-API09-012
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_clean_passes(self):
        """
        @tc TC-API09-012-J01
        @story US-API09-012
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

