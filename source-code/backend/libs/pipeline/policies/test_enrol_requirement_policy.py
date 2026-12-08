"""
@file     libs/pipeline/policies/test_enrol_requirement_policy.py
@module   Device API: capture stage
@description
  Tests of the capture stage, its ports and policies.
  In plain words: the gate verdict is obeyed, a challenge works once, a caller cannot switch a check off.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/policies/test_enrol_requirement_policy.py
@lld-synced v0.1
@status   built
@story    US-API01-003
@subtask  ST-API01-003-BE-06
"""

import pytest

from libs.common import InvalidRequestException
from libs.pipeline import EnrolRequirementPolicy, GateProfilePolicy, TenantCheckPolicy


class Reader:
    def __init__(self, liveness_on: bool, min_photos: int) -> None:
        self.policy = TenantCheckPolicy(0.6, 0.4, True, liveness_on, min_photos, False, False, False, False)

    def read(self, tenant_id: str) -> TenantCheckPolicy:
        return self.policy


class TestEnrolRequirement:
    """
    @class TestEnrolRequirement
    @story US-API01-003
    @subtask ST-API01-003-BE-06
    In plain words: the tests of the enrol requirement and the enrol profile.
    """

    def test_caller_cannot_loosen(self):
        """
        @tc TC-API01-003-S01
        @story US-API01-003
        @owasp A01 AC-SEC-API-01-14
        """
        for flag in (False, None):
            assert EnrolRequirementPolicy(Reader(True, 2)).effective("t", flag, 2).liveness_on is True
        with pytest.raises(InvalidRequestException) as seen:
            EnrolRequirementPolicy(Reader(True, 3)).effective("t", False, 2)
        assert seen.value.issues[0]["field"] == "frames"

    def test_caller_can_tighten(self):
        """
        @tc TC-API01-003-J01
        @story US-API01-003
        """
        assert EnrolRequirementPolicy(Reader(False, 1)).effective("t", True, 1).liveness_on is True
        assert EnrolRequirementPolicy(Reader(False, 1)).effective("t", False, 1).liveness_on is False
        assert EnrolRequirementPolicy(Reader(False, 1)).effective("t", "yes", 1).liveness_on is False  # only a real True counts

    def test_enrol_profile_numbers(self):
        """
        @tc TC-API01-002-J01
        @story US-API01-002
        """
        p = GateProfilePolicy().enrol_profile()
        assert (p.min_face_height_pct, p.min_face_height_px, p.min_sharpness) == (20.0, 80, 45.0)
        assert (p.min_brightness, p.max_brightness, p.max_second_face_pct) == (38.0, 225.0, 20.0)
