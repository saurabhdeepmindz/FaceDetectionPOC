"""
@file     libs/telemetry/policies/parameter_target_policy.py
@module   Accuracy and speed dashboard
@description
  The eight parameters of the Accuracy and Speed Dashboard with their targets and the rule that sets a status.
  In plain words: `TARGETS` is the one reference table (FR-043, Suggested until ABC confirms); `status_of(value, target)` answers met, close_to_limit, not_met or not_available from the stored value only,
  so no screen or request can set a status or a target.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN10-001
@subtask  ST-TEN10-001-BE-09
@contract C-TEN10-01
@owasp   A04 AC-SEC-TEN-17-02
"""
from dataclasses import dataclass

CLOSE_SHARE = 0.8


@dataclass(frozen=True)
class Target:
    """One parameter: its key, name, unit, text of the target and the limits (`upper` for a ceiling, `lower` and `upper` for a range)."""

    key: str
    name: str
    unit: str
    text: str
    upper: float
    lower: float | None = None
    source: str = "measured"


TARGETS: tuple[Target, ...] = (
    Target("far", "FAR (false accept rate)", "%", "below 0.1%", 0.1),
    Target("frr", "FRR (false reject rate)", "%", "below 3%", 3.0),
    Target("apcer", "APCER (spoof accepted)", "%", "below 1%", 1.0),
    Target("bpcer", "BPCER (real person refused)", "%", "below 3%", 3.0),
    Target("avg_ms", "Response time (average)", "ms", "below 250 ms", 250.0, source="live"),
    Target("p95_ms", "Response time p95", "ms", "below 250 ms", 250.0, source="live"),
    Target("throughput", "Throughput", "checks/s per server", "15 to 25 checks/s", 25.0, lower=15.0, source="measured"),
    Target("errors", "Server errors", "%", "below 0.1%", 0.1, source="live"),
)
STATUSES = ("met", "close_to_limit", "not_met", "not_available")


class ParameterTargetPolicy:
    """
    @class ParameterTargetPolicy
    @story US-TEN10-001
    @subtask ST-TEN10-001-BE-09
    @contract C-TEN10-01
    @owasp A04 AC-SEC-TEN-17-02
    In plain words: a ceiling is met inside it (below the limit), close to the limit from 80 percent of it and not met at or above it; a range is met inside it and not met outside it; no value is not available.
    @dependencies none
    Class RTM: US-TEN10-001 | ST-TEN10-001-BE-09 | C-TEN10-01 | A04 AC-SEC-TEN-17-02
    """

    @staticmethod
    def status_of(value: float | None, target: Target) -> str:
        """The status of one value against its target."""
        if value is None:
            return "not_available"
        if target.lower is not None:
            return "met" if target.lower <= value <= target.upper else "not_met"
        if value >= target.upper:
            return "not_met"
        return "close_to_limit" if value >= round(target.upper * CLOSE_SHARE, 9) else "met"
