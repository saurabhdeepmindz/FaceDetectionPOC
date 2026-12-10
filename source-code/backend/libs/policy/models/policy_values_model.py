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
from dataclasses import dataclass

FIELDS = ("match_threshold", "min_face_px", "max_head_angle_deg", "liveness_threshold")
WHOLE = ("min_face_px", "max_head_angle_deg")


@dataclass(frozen=True)
class PolicyValues:
    """The four numbers of a tenant."""

    match_threshold: float
    min_face_px: int
    max_head_angle_deg: int
    liveness_threshold: float

    def as_dict(self) -> dict[str, float | int]:
        return {f: getattr(self, f) for f in FIELDS}


@dataclass(frozen=True)
class PolicyRanges:
    """The lowest and highest allowed value of each field."""

    low: PolicyValues
    high: PolicyValues

    def as_dict(self) -> dict[str, dict[str, float | int]]:
        return {f: {"min": getattr(self.low, f), "max": getattr(self.high, f)} for f in FIELDS}


DEFAULT_VALUES = PolicyValues(0.42, 80, 25, 0.58)  # the pass mark starts at the value the platform used before it was connected (R88)
DEFAULT_RANGES = PolicyRanges(PolicyValues(0.30, 40, 5, 0.58), PolicyValues(0.60, 300, 45, 0.95))  # never weaker than the platform's tested limit
