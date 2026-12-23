"""
@file     libs/parameters/policies/parameter_catalogue_policy.py
@module   Tenant parameters
@description
  The catalogue of parameters a tenant may ask to change, with defaults, ranges and the rule that checks a value.
  In plain words: the platform owns this list (in code, not in a request); `check` answers why a value is refused or None; a tenant may only move a value inside the range and, where `safe` is set, not past the default in the unsafe direction.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT05-001, US-PLT05-002
@subtask  ST-PLT05-001-BE-02
@contract C-PLT05-01, C-PLT05-02
@owasp   A01 A04 AC-SEC-PLT05-001
"""
from dataclasses import dataclass

from config.policy import PolicySettings


@dataclass(frozen=True)
class Parameter:
    """One catalogue entry: whole-number values only."""

    key: str
    name: str
    unit: str
    default: int
    low: int
    high: int
    safe: str | None = None  # "down": a tenant may not go above the default; "up": not below it; None: anywhere in the range

    def as_dict(self) -> dict[str, object]:
        return {"key": self.key, "name": self.name, "unit": self.unit, "default": self.default, "min": self.low, "max": self.high, "safe": self.safe}


CATALOGUE: tuple[Parameter, ...] = (
    Parameter("check_retention_days", "Days the check log is kept", "days", 92, 30, 92, safe="down"),
    Parameter("dashboard_default_days", "Days shown by the Dashboard at first", "days", 7, 1, 92),
    Parameter("export_row_limit", "Rows in one CSV export", "rows", 100_000, 1_000, 100_000, safe="down"),
    # The four match strictness values (R63). Whole numbers: the match and liveness thresholds are kept in hundredths (42 is 0.42).
    Parameter("match_threshold_pct", "Match threshold (hundredths)", "hundredths", 42, 30, 60),
    Parameter("min_face_px", "Smallest face (pixels)", "pixels", 80, 40, 300),
    Parameter("max_head_angle_deg", "Largest head angle (degrees)", "degrees", 25, 5, 45),
    Parameter("liveness_threshold_pct", "Liveness threshold (hundredths)", "hundredths", 58, PolicySettings().liveness_floor_pct, 95),  # R133: the lowest value is the platform floor (default 45)
    # R133: the gate limits a tenant may hold (whole numbers; the keys do not end in _pct so the console shows them as they are). The ranges equal the group-limit ranges.
    Parameter("min_face_height_percent", "Smallest face height (percent of the picture)", "percent", 20, 5, 60),
    Parameter("max_centre_offset_percent", "Largest distance from the centre (percent)", "percent", 25, 10, 50),
    Parameter("max_yaw_deg", "Largest head turn left or right (degrees)", "degrees", 25, 5, 45),
    Parameter("max_pitch_deg", "Largest head nod up or down (degrees)", "degrees", 20, 5, 45),
    Parameter("max_roll_deg", "Largest head roll (degrees)", "degrees", 20, 5, 45),
)
POLICY_KEYS = ("match_threshold_pct", "min_face_px", "max_head_angle_deg", "liveness_threshold_pct")
GATE_KEYS = ("min_face_height_percent", "max_centre_offset_percent", "max_yaw_deg", "max_pitch_deg", "max_roll_deg")  # R133: kept in tenant_policy columns too
BY_KEY = {p.key: p for p in CATALOGUE}


class ParameterCataloguePolicy:
    """
    @class ParameterCataloguePolicy
    @story US-PLT05-001, US-PLT05-002
    @subtask ST-PLT05-001-BE-02
    @contract C-PLT05-01, C-PLT05-02
    @owasp A01 A04 AC-SEC-PLT05-001
    In plain words: `find` gives an entry or None; `check` says `type`, `range` or `unsafe` or None. A bool is not a whole number. `check` is used with the range in force now, never one sent with the request.
    @dependencies none
    Class RTM: US-PLT05-001 | ST-PLT05-001-BE-02 | C-PLT05-01 | A01 A04
    """

    @staticmethod
    def find(key: object) -> Parameter | None:
        return BY_KEY.get(key) if isinstance(key, str) else None

    @staticmethod
    def check(parameter: Parameter, value: object, tenant: bool = True) -> str | None:
        if isinstance(value, bool) or not isinstance(value, int):
            return "type"
        if not parameter.low <= value <= parameter.high:
            return "range"
        if tenant and ((parameter.safe == "down" and value > parameter.default) or (parameter.safe == "up" and value < parameter.default)):
            return "unsafe"
        return None
