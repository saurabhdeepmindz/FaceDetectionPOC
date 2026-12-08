"""
@file     scripts/security_report.py
@module   Security test set
@description
  Writes one security report for EPIC-API-09 (the security test of FR-045.2) from the saved pytest outputs.
  In plain words: reads the saved results of the security tests and writes one page that says how many
  passed, failed or were skipped (with the reason), and which test cases are covered.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/security_report.py
@lld-synced v0.1
@status   built
@story    US-SEC01-028
@subtask  ST-SEC01-028-IN-04
"""
import re
import sys
from collections import Counter
from pathlib import Path

REPORT_NAME = "SECURITY-REPORT.md"
RESULT_LINE = re.compile(r"^(PASSED|FAILED|ERROR|XFAIL|XPASS)\s+(\S+)")
SKIP_LINE = re.compile(r"^SKIPPED\s+\[\d+\]\s+(\S+?):\d+:\s*(.*)$")
TC_NAME = re.compile(r"test_tc_sec01_(\d{3})_([a-z])(\d{2})")
BAD = {"FAILED", "ERROR"}


class SecurityReportBuilder:
    """
    @class SecurityReportBuilder
    @story US-SEC01-028
    @subtask ST-SEC01-028-IN-04
    In plain words: writes one report for EPIC-API-09 (the security test of FR-045.2).
    @dependencies none
    Class RTM: US-SEC01-028 | ST-SEC01-028-IN-04 | no contract
    """

    def build(self, results_folder) -> Path:
        """
        @method SecurityReportBuilder.build
        @story US-SEC01-028
        Reads every `report.txt` (pytest -rA output) under the folder and writes SECURITY-REPORT.md in
        it. The verdict is FAIL when a test failed or errored, when a security test was skipped (listed
        with its reason, never silent), or when no result was found. Returns the report path.
        """
        folder = Path(results_folder)
        outcomes: list[tuple[str, str]] = []
        skipped: list[tuple[str, str]] = []
        files = sorted(folder.rglob("report.txt"))
        for file in files:
            self._read(file, outcomes, skipped)
        text = self._render(files, outcomes, skipped, folder)
        report = folder / REPORT_NAME
        report.write_text(text, encoding="utf-8")
        return report

    @staticmethod
    def _read(file: Path, outcomes: list, skipped: list) -> None:
        for line in file.read_text(encoding="utf-8", errors="replace").splitlines():
            if m := RESULT_LINE.match(line):
                outcomes.append((m.group(1), m.group(2).split(" - ")[0]))
            elif m := SKIP_LINE.match(line):
                skipped.append((m.group(1), m.group(2).strip()))

    def _render(self, files, outcomes, skipped, folder: Path) -> str:
        counts = Counter(status for status, _ in outcomes)
        bad = [name for status, name in outcomes if status in BAD]
        verdict = "PASS" if outcomes and not bad and not skipped else "FAIL"
        lines = [f"# Security report: {verdict}", "",
                 f"Results read from {len(files)} file(s) under `{folder.name}`.", "",
                 "| Passed | Failed | Errors | Skipped |", "|---|---|---|---|",
                 f"| {counts['PASSED']} | {counts['FAILED']} | {counts['ERROR']} | {len(skipped)} |", ""]
        lines += self._cases(outcomes)
        lines += self._list("Failed or errored", [f"`{n}`" for n in bad])
        lines += self._list("Skipped (reason given)", [f"`{n}`: {r or 'no reason given'}" for n, r in skipped])
        if not outcomes:
            lines += ["No test result was found; the report fails closed.", ""]
        return "\n".join(lines)

    @staticmethod
    def _cases(outcomes) -> list[str]:
        cases: dict[str, str] = {}
        for status, name in outcomes:
            if m := TC_NAME.search(name):
                case = f"TC-SEC01-{m.group(1)}-{m.group(2).upper()}{m.group(3)}"
                if cases.get(case) != "FAILED":
                    cases[case] = "PASSED" if status == "PASSED" else "FAILED"
        if not cases:
            return []
        return ["## Test cases covered", "", "| Test case | Result |", "|---|---|",
                *[f"| {c} | {cases[c]} |" for c in sorted(cases)], ""]

    @staticmethod
    def _list(title: str, items: list[str]) -> list[str]:
        return [f"## {title}", "", *[f"- {i}" for i in items], ""] if items else []


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("usage: security_report.py <results_folder>")
        return 2
    report = SecurityReportBuilder().build(argv[1])
    verdict = report.read_text(encoding="utf-8").splitlines()[0]
    print(f"{verdict} ({report})")
    return 0 if verdict.endswith("PASS") else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
