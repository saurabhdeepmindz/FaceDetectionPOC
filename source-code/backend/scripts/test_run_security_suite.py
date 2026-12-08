"""
@file     scripts/test_run_security_suite.py
@module   Security test set
@description
  Tests of the security suite runner.
  In plain words: the runner passes only when the saved security results are all green and the two named cases ran.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/test_run_security_suite.py
@lld-synced v0.1
@status   built
@story    US-SEC01-028
@subtask  ST-SEC01-028-IN-03
"""
import os
import subprocess
import sys
from pathlib import Path

import pytest

from scripts.run_security_suite import REQUIRED, SecuritySuiteRunner

ROUTE = "PASSED tests/security/test_route_inventory.py::TestRouteInventory::test_every_route_has_guard_or_public_entry\n"
ROLE = "PASSED tests/security/test_role_direct_calls.py::TestRoleDirectCalls::test_direct_call_refused[a-b]\n"
REPO = Path(__file__).resolve().parents[2]


def _plant(folder: Path, text: str) -> Path:
    (folder / "report.txt").write_text(text, encoding="utf-8")
    return folder


class TestRunSecuritySuite:
    """
    @class TestRunSecuritySuite
    @story US-SEC01-028
    @subtask ST-SEC01-028-IN-03
    @owasp A01 AC-SEC-PLT-01
    @owasp A01 AC-SEC-PLT-03
    In plain words: the tests of the suite runner.
    """

    def test_green_results_with_both_cases_pass(self, tmp_path):
        """
        @tc TC-SEC01-028-S01
        @story US-SEC01-028
        @ac AC-SEC01-028-01
        In plain words: the route guard case ran and passed, and the whole report is clean, so the suite passes.
        """
        assert SecuritySuiteRunner().run(_plant(tmp_path, ROUTE + ROLE)) == []
        assert (tmp_path / "SECURITY-REPORT.md").read_text(encoding="utf-8").startswith("# Security report: PASS")

    def test_direct_call_case_missing_fails(self, tmp_path):
        """
        @tc TC-SEC01-028-S02
        @story US-SEC01-028
        @ac AC-SEC01-028-02
        In plain words: when the direct-call case did not run, the suite fails and names it; a silent gap is not a pass.
        """
        findings = SecuritySuiteRunner().run(_plant(tmp_path, ROUTE))
        assert any("test_direct_call_refused" in f for f in findings)

    def test_failed_case_fails(self, tmp_path):
        """
        @tc -
        @story US-SEC01-028
        In plain words: a failed security test fails the suite.
        """
        text = ROUTE + ROLE.replace("PASSED", "FAILED") + "PASSED tests/security/test_x.py::test_other\n"
        findings = SecuritySuiteRunner().run(_plant(tmp_path, text))
        assert findings and any("security report" in f for f in findings)

    def test_missing_or_empty_folder_fails(self, tmp_path):
        """
        @tc -
        @story US-SEC01-028
        In plain words: no result folder, or an empty one, fails closed.
        """
        assert SecuritySuiteRunner().run(tmp_path / "none")
        assert SecuritySuiteRunner().run(tmp_path)

    def test_required_names_are_the_two_cases(self):
        """
        @tc -
        @story US-SEC01-028
        In plain words: the runner demands the guard case and the direct-call case by their test names.
        """
        assert set(REQUIRED) == {"test_every_route_has_guard_or_public_entry", "test_direct_call_refused"}

    @pytest.mark.security
    def test_starts_as_plain_script_from_repo_root(self, tmp_path):
        """
        @tc -
        @story US-SEC01-028
        In plain words: started like the Jenkinsfile does (no PYTHONPATH), it exits 0 on good results and 1 on a gap.
        """
        env = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}
        run = [sys.executable, "backend/scripts/run_security_suite.py", str(_plant(tmp_path, ROUTE + ROLE))]
        assert subprocess.run(run, cwd=REPO, env=env, capture_output=True, text=True, check=False).returncode == 0
        run[-1] = str(_plant(tmp_path, ROUTE))
        done = subprocess.run(run, cwd=REPO, env=env, capture_output=True, text=True, check=False)
        assert done.returncode == 1 and "Traceback" not in done.stderr
