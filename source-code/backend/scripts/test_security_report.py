"""
@file     scripts/test_security_report.py
@module   Security test set
@description
  Tests of the security report builder.
  In plain words: plants saved test outputs in a temporary folder and checks the report counts them,
  names the test cases, lists skips with a reason, and fails when something failed or nothing was found.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/test_security_report.py
@lld-synced v0.1
@status   built
@story    US-SEC01-028
@subtask  ST-SEC01-028-IN-04
"""
from scripts.security_report import REPORT_NAME, SecurityReportBuilder, main

GOOD = (
    "PASSED libs/a/test_a.py::TestA::test_tc_sec01_024_s04\n"
    "PASSED libs/a/test_a.py::TestA::test_other\n"
)
BAD = GOOD + "FAILED libs/b/test_b.py::TestB::test_tc_sec01_027_s02 - assert False\n"
SKIP = GOOD + "SKIPPED [1] tests/security/test_x.py:12: control not built (INTERNAL-TBD-Future)\n"


def _plant(tmp_path, text: str):
    sub = tmp_path / "2026-12-06_W1P4"
    sub.mkdir()
    (sub / "report.txt").write_text(text, encoding="utf-8")
    return tmp_path


class TestSecurityReport:
    """
    @class TestSecurityReport
    @story US-SEC01-028
    @subtask ST-SEC01-028-IN-04
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_clean_results_pass_with_cases_listed(self, tmp_path):
        """
        @tc -
        @story US-SEC01-028
        In plain words: all-passing results give a PASS report with the counts and the test case covered.
        """
        report = SecurityReportBuilder().build(_plant(tmp_path, GOOD))
        text = report.read_text(encoding="utf-8")
        assert report.name == REPORT_NAME and text.startswith("# Security report: PASS")
        assert "| 2 | 0 | 0 | 0 |" in text and "| TC-SEC01-024-S04 | PASSED |" in text

    def test_failure_fails_the_report(self, tmp_path):
        """
        @tc -
        @story US-SEC01-028
        In plain words: one failed test makes the report FAIL, names the test, and marks its case failed.
        """
        text = SecurityReportBuilder().build(_plant(tmp_path, BAD)).read_text(encoding="utf-8")
        assert text.startswith("# Security report: FAIL")
        assert "| TC-SEC01-027-S02 | FAILED |" in text and "test_tc_sec01_027_s02" in text
        assert main(["report", str(tmp_path)]) == 1

    def test_skip_is_listed_with_reason_and_fails(self, tmp_path):
        """
        @tc -
        @story US-SEC01-028
        In plain words: a skipped security test is never silent: it is listed with its reason and the report fails.
        """
        text = SecurityReportBuilder().build(_plant(tmp_path, SKIP)).read_text(encoding="utf-8")
        assert text.startswith("# Security report: FAIL") and "control not built (INTERNAL-TBD-Future)" in text

    def test_no_results_fails_closed(self, tmp_path):
        """
        @tc -
        @story US-SEC01-028
        In plain words: a folder with no saved results gives a FAIL report instead of an empty PASS.
        """
        text = SecurityReportBuilder().build(tmp_path).read_text(encoding="utf-8")
        assert text.startswith("# Security report: FAIL") and "fails closed" in text
        assert main(["report"]) == 2
