"""
@file     libs/policy/models/policy_values_model.py
@module   Match policy
@description
  The four match values, their defaults and the allowed ranges.
  In plain words: strictness 0.42 (0.30 to 0.60), face size 80 px (40 to 300), head angle 25 degrees (5 to 45), live-person pass mark 0.58 (0.58 to 0.95); the platform can narrow the ranges later (EPIC-PLT-02).
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN06-001, US-TEN06-002, US-TEN06-003, US-TEN06-004
@subtask  ST-TEN06-001-BE-01
@contract C-TEN06-01, C-TEN06-02, C-TEN06-04
@owasp   A01 A03 A04 A09 AC-SEC-TEN-13-01
"""
from dataclasses import dataclass, fields, replace

from config.policy import PolicySettings

FIELDS = ("match_threshold", "min_face_px", "max_head_angle_deg", "liveness_threshold")
WHOLE = ("min_face_px", "max_head_angle_deg")
# R133: five more limits a tenant may hold (whole numbers, NULL = the platform standard). The names are the catalogue keys.
GATE_FIELDS = ("min_face_height_percent", "max_centre_offset_percent", "max_yaw_deg", "max_pitch_deg", "max_roll_deg")
ALL_FIELDS = FIELDS + GATE_FIELDS
GATE_STANDARD: dict[str, int] = {"min_face_height_percent": 20, "max_centre_offset_percent": 25, "max_yaw_deg": 25, "max_pitch_deg": 20, "max_roll_deg": 20}  # the enrolment profile (GateProfilePolicy)
GATE_LOW: dict[str, int] = {"min_face_height_percent": 5, "max_centre_offset_percent": 10, "max_yaw_deg": 5, "max_pitch_deg": 5, "max_roll_deg": 5}  # equal to the group-limit ranges
GATE_HIGH: dict[str, int] = {"min_face_height_percent": 60, "max_centre_offset_percent": 50, "max_yaw_deg": 45, "max_pitch_deg": 45, "max_roll_deg": 45}


@dataclass(frozen=True)
class PolicyValues:
    """The four numbers of a tenant and (R133) its five gate limits; a gate limit of None means the platform standard."""

    match_threshold: float
    min_face_px: int
    max_head_angle_deg: int
    liveness_threshold: float
    min_face_height_percent: int | None = None
    max_centre_offset_percent: int | None = None
    max_yaw_deg: int | None = None
    max_pitch_deg: int | None = None
    max_roll_deg: int | None = None

    def as_dict(self) -> dict[str, float | int | None]:
        """All nine values; a gate limit nobody set is None."""
        return {f: getattr(self, f) for f in ALL_FIELDS}

    def shown(self) -> dict[str, float | int]:
        """All nine values for the console: a gate limit nobody set shows the standard."""
        return {f: (GATE_STANDARD[f] if getattr(self, f) is None and f in GATE_STANDARD else getattr(self, f)) for f in ALL_FIELDS}

    def gate_limits(self) -> dict[str, int]:
        """The gate limits that were set (what a check applies on top of the standard)."""
        return {f: int(getattr(self, f)) for f in GATE_FIELDS if getattr(self, f) is not None}

    def with_gate(self, limits: dict[str, int | None]) -> "PolicyValues":
        return replace(self, **{f: limits[f] for f in GATE_FIELDS if f in limits})  # type: ignore[arg-type]


@dataclass(frozen=True)
class PolicyRanges:
    """The lowest and highest allowed value of each field."""

    low: PolicyValues
    high: PolicyValues

    def as_dict(self) -> dict[str, dict[str, float | int]]:
        return {f: {"min": getattr(self.low, f), "max": getattr(self.high, f)} for f in ALL_FIELDS}


_FLOOR = PolicySettings().liveness_floor  # R133: the lowest pass mark is a platform setting (default 0.45)
DEFAULT_VALUES = PolicyValues(0.42, 80, 25, 0.58)  # the pass mark starts at the value the platform used before it was connected (R88); the gate limits start unset (standard)
DEFAULT_RANGES = PolicyRanges(PolicyValues(0.30, 40, 5, _FLOOR, **GATE_LOW), PolicyValues(0.60, 300, 45, 0.95, **GATE_HIGH))  # the pass mark may go down to the platform floor, never below it
assert {f.name for f in fields(PolicyValues)} == set(ALL_FIELDS)
