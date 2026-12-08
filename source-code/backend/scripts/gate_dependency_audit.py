"""
@file     scripts/gate_dependency_audit.py
@module   Configuration and delivery
@description
  pip-audit and npm audit; critical or high with a fix stops the build; without a fix it is logged with a reason.
  In plain words: pip-audit and npm audit; critical or high with a fix stops the build; without a fix it is logged with a reason.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/gate_dependency_audit.py
@lld-synced v0.1
@status   built
@story    US-SEC01-023
@subtask  ST-SEC01-023-BE-02
"""
import json
import shutil
import subprocess
import sys
from collections.abc import Callable
from pathlib import Path

BACKEND = str(Path(__file__).resolve().parents[1])  # runs as a plain script from the repo root
if BACKEND not in sys.path:
    sys.path.insert(0, BACKEND)

from scripts.gate_common import GateResult

Runner = Callable[[list[str], Path], tuple[int, str]]
BLOCKING = ("critical", "high")
TOOL_TIMEOUT_SECONDS = 600


def _run_tool(command: list[str], cwd: Path) -> tuple[int, str]:
    """Runs one of the two fixed audit commands (no shell). An audit tool exits non-zero when it finds something."""
    if command == ["pip-audit", "--format", "json"]:
        done = subprocess.run([shutil.which("pip-audit") or "pip-audit", "--format", "json"], cwd=cwd, check=False,
                              capture_output=True, text=True, timeout=TOOL_TIMEOUT_SECONDS)
    elif command == ["npm", "audit", "--json"]:  # Windows: npm is a .cmd file
        done = subprocess.run([shutil.which("npm") or "npm", "audit", "--json"], cwd=cwd, check=False,
                              capture_output=True, text=True, timeout=TOOL_TIMEOUT_SECONDS)
    else:
        raise ValueError("not one of the fixed audit commands")
    return done.returncode, done.stdout


class DependencyAuditGate:
    """
    @class DependencyAuditGate
    @story US-SEC01-023
    @subtask ST-SEC01-023-BE-02
    @owasp A06 AC-SEC-PLT-31
    In plain words: pip-audit and npm audit; critical or high with a fix stops the build; without a fix it is
    logged with a reason.
    @dependencies GateResult
    Class RTM: US-SEC01-023 | ST-SEC01-023-BE-02 | no contract | A06 AC-SEC-PLT-31
    """

    def __init__(self, root: str | Path = ".", runner: Runner | None = None) -> None:
        self._root = Path(root)
        self._runner = runner or _run_tool

    def run(self) -> GateResult:
        """
        @method DependencyAuditGate.run
        @story US-SEC01-023
        Step 1: run `pip-audit` (backend) and `npm audit` (frontend, when it has a package.json). A critical or
        high finding with a fix stops the build; one without a fix, or below high, is kept as a note with its
        reason. pip-audit states no severity, so a finding without one counts as high. A tool that cannot run
        or gives unreadable output fails the gate (never passes on silence).
        """
        blocking: list[str] = []
        notes: list[str] = []
        self._collect("pip-audit", ["pip-audit", "--format", "json"], self._root / "backend", self._read_pip, blocking, notes)
        console = self._root / "frontend"
        if (console / "package.json").exists():
            self._collect("npm audit", ["npm", "audit", "--json"], console, self._read_npm, blocking, notes)
        if blocking:
            return GateResult.fail(blocking + notes, "serious findings with a fix")
        return GateResult(passed=True, message="no serious finding with a fix", findings=notes)

    def _collect(self, label, command, cwd, reader, blocking, notes) -> None:
        try:
            _, output = self._runner(command, cwd)
            items = reader(json.loads(output))
        except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.SubprocessError):
            blocking.append(f"{label}: could not run or its output could not be read")
            return
        for finding, serious, has_fix in items:
            if serious and has_fix:
                blocking.append(finding)
            else:
                notes.append(f"{finding}: " + ("no fix available, logged" if serious else "below high, logged"))

    @staticmethod
    def _read_pip(data: dict) -> list[tuple[str, bool, bool]]:
        found = []
        for dep in data["dependencies"]:
            for vuln in dep.get("vulns") or []:
                fixes = vuln.get("fix_versions") or []
                severity = str(vuln.get("severity") or "").lower()
                text = f"pip-audit: {dep['name']} {dep.get('version', '')} {vuln.get('id', '?')}"
                if fixes:
                    text += f" (fix: {', '.join(fixes)})"
                found.append((text, severity in BLOCKING or not severity, bool(fixes)))
        return found

    @staticmethod
    def _read_npm(data: dict) -> list[tuple[str, bool, bool]]:
        found = []
        for name, entry in data["vulnerabilities"].items():
            severity = str(entry.get("severity", "")).lower()
            fix = entry.get("fixAvailable")
            text = f"npm audit: {name} ({severity or 'unknown'})"
            if isinstance(fix, dict):
                text += f" (fix: {fix.get('name', name)} {fix.get('version', '')})".replace(" )", ")")
            found.append((text, severity in BLOCKING or not severity, bool(fix)))
        return found


def main(argv: list[str]) -> int:
    result = DependencyAuditGate(argv[1] if len(argv) > 1 else ".").run()
    for finding in result.findings:
        print(finding)
    print(("PASS: " if result.passed else "FAIL: ") + result.message)
    return result.exit_code


if __name__ == "__main__":
    sys.exit(main(sys.argv))
