"""
@file     scripts/gate_common.py
@module   Configuration and delivery
@description
  The result every pipeline gate returns.
  In plain words: a gate says pass, or fail with the reasons; the pipeline uses the exit code.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/gate_common.py
@lld-synced v0.1
@status   built
@story    US-SEC01-023
@subtask  ST-SEC01-023-BE-01
"""
from dataclasses import dataclass, field


@dataclass(frozen=True)
class GateResult:
    """
    @class GateResult
    @story US-SEC01-023
    @subtask ST-SEC01-023-BE-01
    In plain words: pass or fail of one gate, with its findings (never a secret value).
    @dependencies none
    Class RTM: US-SEC01-023 | ST-SEC01-023-BE-01 | no contract
    """

    passed: bool
    message: str = ""
    findings: list[str] = field(default_factory=list)

    @property
    def exit_code(self) -> int:
        """0 when the gate passed, 1 when it failed."""
        return 0 if self.passed else 1

    @classmethod
    def ok(cls, message: str = "") -> "GateResult":
        """A passing result; may carry a note."""
        return cls(passed=True, message=message)

    @classmethod
    def fail(cls, findings: list[str], message: str = "") -> "GateResult":
        """A failing result; it must name at least one finding."""
        if not findings:
            raise ValueError("a failed gate must name its findings")
        return cls(passed=False, message=message, findings=list(findings))
