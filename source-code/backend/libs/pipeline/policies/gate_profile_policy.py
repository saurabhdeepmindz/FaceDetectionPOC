"""
@file     libs/pipeline/policies/gate_profile_policy.py
@module   Device API: capture stage
@description
  The limits the gate uses when enrolling: face height 20 percent and 80 pixels, sharpness 45, brightness 38 to 225, second face under 20 percent.
  In plain words: enrolling is stricter than a daily check, because the template is kept; the numbers live in one place.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/policies/gate_profile_policy.py
@lld-synced v0.1
@status   built
@story    US-API01-002
@subtask  ST-API01-002-BE-12
@contract C-API01-01
"""

from collections.abc import Mapping
from dataclasses import replace
from typing import ClassVar

from libs.pipeline.ports.presence_gate_port import GateProfile


class GateProfilePolicy:
    """
    @class GateProfilePolicy
    @story US-API01-002
    @subtask ST-API01-002-BE-12
    @contract C-API01-01
    In plain words: `enrol_profile()` returns the enrolment limits. Centre offset 25 percent and head angles 25 / 20 / 20 degrees
    are working values (not in the LLD text); EPIC-API-04 settings replace them.
    @dependencies GateProfile
    Class RTM: US-API01-002 | ST-API01-002-BE-12 | C-API01-01
    """

    TENANT_LIMITS: ClassVar[dict[str, str]] = {"min_face_height_percent": "min_face_height_pct", "max_centre_offset_percent": "max_center_offset_pct", "max_yaw_deg": "max_yaw",
                     "max_pitch_deg": "max_pitch", "max_roll_deg": "max_roll"}  # R133: the tenant's gate limit (catalogue key) -> the GateProfile field

    def with_saved(self, min_face_px: int | None, max_head_angle_deg: int | None, limits: Mapping[str, float] | None = None) -> GateProfile:
        """
        @method GateProfilePolicy.with_saved
        @story US-TEN06-003, US-API04-005
        The enrolment profile with the tenant's saved face size (pixels) and head angle (degrees). The one angle can only tighten pitch and roll, never loosen them.
        R133: a limit the tenant set for itself (`limits`: face height percent, distance from the centre, yaw, pitch, roll) is applied last and may loosen or tighten that one value.
        """
        base = self.enrol_profile()
        if min_face_px is not None or max_head_angle_deg is not None:
            angle = float(max_head_angle_deg) if max_head_angle_deg is not None else base.max_yaw
            base = replace(base, min_face_height_px=int(min_face_px) if min_face_px is not None else base.min_face_height_px,
                           max_yaw=angle, max_pitch=min(base.max_pitch, angle), max_roll=min(base.max_roll, angle))
        own = {self.TENANT_LIMITS[k]: float(v) for k, v in (limits or {}).items() if k in self.TENANT_LIMITS and v is not None}
        return replace(base, **own) if own else base  # type: ignore[arg-type]

    def enrol_profile(self) -> GateProfile:
        """
        @method GateProfilePolicy.enrol_profile
        @story US-API01-002
        """
        return GateProfile(min_face_height_pct=20.0, min_face_height_px=80, min_sharpness=45.0, min_brightness=38.0, max_brightness=225.0,
                           max_second_face_pct=20.0, max_center_offset_pct=25.0, max_yaw=25.0, max_pitch=20.0, max_roll=20.0)
