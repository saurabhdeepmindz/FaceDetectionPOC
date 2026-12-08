"""
@file     libs/pipeline/policies/test_enrol_requirement_policy.py
@module   Input handling
@description
  Integrator developer is stopped from enrolling a photo of a photo or a phone screen.
  In plain words: Integrator developer is stopped from enrolling a photo of a photo or a phone screen. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/policies/test_enrol_requirement_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API01-003
@subtask  ST-API01-003-BE-06
"""

class TestEnrolRequirement:
    """
    @class TestEnrolRequirement
    @story US-API01-003
    @subtask ST-API01-003-BE-06
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_caller_cannot_loosen(self):
        """
        @tc TC-API01-003-J01
        @story US-API01-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_caller_can_tighten(self):
        """
        @tc TC-API01-003-J02
        @story US-API01-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

