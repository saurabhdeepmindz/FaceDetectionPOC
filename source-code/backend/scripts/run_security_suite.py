"""
@file     scripts/run_security_suite.py
@module   Security test set
@description
  Security test set run per release: reads the saved pytest results of the security marker, writes the security
  report and fails when anything failed, was skipped, or when a required case did not run.
  In plain words: the one command that says whether the security tests of the release are green.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/run_security_suite.py
@lld-synced v0.1
@status   built
@story    US-SEC01-028
@subtask  ST-SEC01-028-IN-03
"""
import re
import sys
from pathlib import Path

BACKEND = str(Path(__file__).resolve().parents[1])  # runs as a plain script from the repo root
if BACKEND not in sys.path:
    sys.path.insert(0, BACKEND)

from scripts.security_report import SecurityReportBuilder

DEFAULT_FOLDER = "test-results/security"
# test name -> the criterion it closes
REQUIRED = {
    "test_every_route_has_guard_or_public_entry": "AC-SEC01-028-01 (TC-SEC01-028-S01)",
    "test_direct_call_refused": "AC-SEC01-028-02 (TC-SEC01-028-S02)",
}


class SecuritySuiteRunner:
    """
    @class SecuritySuiteRunner
    @story US-SEC01-028
    @subtask ST-SEC01-028-IN-03
    @owasp A01 AC-SEC-PLT-01
    @owasp A01 AC-SEC-PLT-03
    In plain words: fails the release when a security test failed or did not run, or a named case is missing.
    @dependencies SecurityReportBuilder
    Class RTM: US-SEC01-028 | ST-SEC01-028-IN-03 | no contract | A01 AC-SEC-PLT-01; A01 AC-SEC-PLT-03
    """

    def run(self, results_folder: str | Path = DEFAULT_FOLDER) -> list[str]:
        """
        @method SecuritySuiteRunner.run
        @story US-SEC01-028
        Builds the security report from the saved results and checks that each required case has a PASSED
        line and no failed one. Returns the findings; an empty list means the suite passes.
        """
        folder = Path(results_folder)
        if not folder.is_dir():
            return [f"security suite: result folder not found: {folder}"]
        report = SecurityReportBuilder().build(folder)
        text = report.read_text(encoding="utf-8")
        findings = [] if text.startswith("# Security report: PASS") else [f"security report says FAIL: {report}"]
        lines = [line for file in sorted(folder.rglob("report.txt"))
                 for line in file.read_text(encoding="utf-8", errors="replace").splitlines()]
        for name, closes in REQUIRED.items():
            status = [line.split()[0] for line in lines if re.match(r"(PASSED|FAILED|ERROR)\b", line) and name in line]
            if "PASSED" not in status or set(status) - {"PASSED"}:
                findings.append(f"security suite: required case did not pass: {name} closes {closes}")
        return findings


def main(argv: list[str]) -> int:
    findings = SecuritySuiteRunner().run(argv[1] if len(argv) > 1 else DEFAULT_FOLDER)
    for line in findings:
        print(line)
    print("Security suite: FAIL" if findings else "Security suite: PASS")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
