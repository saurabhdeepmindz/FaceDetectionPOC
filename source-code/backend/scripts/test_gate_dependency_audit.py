"""
@file     scripts/test_gate_dependency_audit.py
@module   Configuration and delivery
@description
  tests of the dependency audit gate: a serious finding with a fix stops the build, one without a fix is logged with a reason.
  In plain words: tests of the dependency audit gate: a serious finding with a fix stops the build, one without a fix is logged with a reason.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/test_gate_dependency_audit.py
@lld-synced v0.1
@status   built
@story    US-SEC01-023
@subtask  ST-SEC01-023-BE-02
"""
import json
from pathlib import Path

import pytest

from scripts.gate_dependency_audit import DependencyAuditGate, main

OK_PIP = json.dumps({"dependencies": [{"name": "fastapi", "version": "1.0", "vulns": []}]})


def _pip(vulns: list[dict]) -> str:
    return json.dumps({"dependencies": [{"name": "somepkg", "version": "1.0", "vulns": vulns}]})


def _npm(vulns: dict) -> str:
    return json.dumps({"vulnerabilities": vulns})


class FakeRunner:
    """Answers the two audit tools from fixed text; records what was asked (no real tool, no network)."""

    def __init__(self, pip: str = OK_PIP, npm: str = _npm({}), missing: tuple[str, ...] = ()) -> None:
        self.pip, self.npm, self.missing, self.calls = pip, npm, missing, []

    def __call__(self, command: list[str], cwd: Path) -> tuple[int, str]:
        self.calls.append(command[0])
        if command[0] in self.missing:
            raise FileNotFoundError(command[0])
        return (0, self.pip) if command[0] == "pip-audit" else (0, self.npm)


@pytest.fixture
def root(tmp_path):
    (tmp_path / "backend").mkdir()
    (tmp_path / "frontend").mkdir()
    (tmp_path / "frontend" / "package.json").write_text("{}", encoding="utf-8")
    return tmp_path


def _run(root, runner):
    return DependencyAuditGate(root, runner).run()


class TestDependencyAuditGate:
    """
    @class TestDependencyAuditGate
    @story US-SEC01-023
    @subtask ST-SEC01-023-BE-02
    In plain words: the gate stops a build on a fixable serious finding and only logs one that has no fix.
    """

    def test_clean_audit_passes(self, root):
        """
        @tc TC-SEC01-023-S02
        @story US-SEC01-023
        @ac AC-SEC01-023-02
        In plain words: no finding, the build goes on.
        """
        result = _run(root, FakeRunner())
        assert result.passed and result.findings == []

    def test_python_finding_with_fix_stops_the_build(self, root):
        """
        @tc TC-SEC01-023-S02
        @story US-SEC01-023
        @ac AC-SEC01-023-02
        In plain words: a Python finding that has a fixed version fails the gate and names package and fix.
        """
        vuln = {"id": "PYSEC-1", "fix_versions": ["1.2"], "description": "synthetic"}
        result = _run(root, FakeRunner(pip=_pip([vuln])))
        assert not result.passed and result.exit_code == 1
        assert any("somepkg" in f and "PYSEC-1" in f and "1.2" in f for f in result.findings)

    def test_python_finding_without_fix_is_logged_with_reason(self, root):
        """
        @tc TC-SEC01-023-S02
        @story US-SEC01-023
        @ac AC-SEC01-023-02
        In plain words: a finding with no fixed version does not stop the build; it is written down with why.
        """
        result = _run(root, FakeRunner(pip=_pip([{"id": "PYSEC-2", "fix_versions": []}])))
        assert result.passed
        assert any("PYSEC-2" in f and "no fix" in f for f in result.findings)

    def test_python_finding_marked_low_is_logged_not_blocking(self, root):
        """
        @tc TC-SEC01-023-S02
        @story US-SEC01-023
        In plain words: when the tool states a low severity, a fixable finding is logged and does not block.
        """
        vuln = {"id": "PYSEC-3", "fix_versions": ["2.0"], "severity": "low"}
        result = _run(root, FakeRunner(pip=_pip([vuln])))
        assert result.passed and any("PYSEC-3" in f and "below high" in f for f in result.findings)

    @pytest.mark.parametrize("severity", ["critical", "high"])
    def test_npm_serious_finding_with_fix_stops_the_build(self, root, severity):
        """
        @tc TC-SEC01-023-S02
        @story US-SEC01-023
        @ac AC-SEC01-023-02
        In plain words: a critical or high npm finding with a fix fails the gate.
        """
        npm = _npm({"leftpad": {"severity": severity, "fixAvailable": {"name": "leftpad", "version": "2.0.0"}}})
        result = _run(root, FakeRunner(npm=npm))
        assert not result.passed and any("leftpad" in f for f in result.findings)

    def test_npm_serious_finding_without_fix_is_logged(self, root):
        """
        @tc TC-SEC01-023-S02
        @story US-SEC01-023
        @ac AC-SEC01-023-02
        In plain words: a high npm finding with fixAvailable false passes and is logged with a reason.
        """
        result = _run(root, FakeRunner(npm=_npm({"leftpad": {"severity": "high", "fixAvailable": False}})))
        assert result.passed and any("leftpad" in f and "no fix" in f for f in result.findings)

    def test_npm_moderate_finding_is_not_blocking(self, root):
        """
        @tc TC-SEC01-023-S02
        @story US-SEC01-023
        In plain words: a moderate npm finding with a fix is logged and does not block.
        """
        result = _run(root, FakeRunner(npm=_npm({"x": {"severity": "moderate", "fixAvailable": True}})))
        assert result.passed and any("below high" in f for f in result.findings)

    def test_missing_tool_fails_closed(self, root):
        """
        @tc TC-SEC01-023-S02
        @story US-SEC01-023
        @ac AC-SEC01-023-02
        In plain words: if the audit tool cannot run, the gate fails; it never passes on silence.
        """
        result = _run(root, FakeRunner(missing=("pip-audit",)))
        assert not result.passed and any("pip-audit" in f and "could not run" in f for f in result.findings)

    @pytest.mark.parametrize("bad", ["", "not json", "[]", "{}"])
    def test_unreadable_output_fails_closed(self, root, bad):
        """
        @tc TC-SEC01-023-S02
        @story US-SEC01-023
        In plain words: output that is not the expected report fails the gate.
        """
        assert not _run(root, FakeRunner(pip=bad)).passed

    def test_npm_audit_skipped_when_there_is_no_console_project(self, tmp_path):
        """
        @story US-SEC01-023
        In plain words: with no frontend/package.json, only pip-audit runs.
        """
        (tmp_path / "backend").mkdir()
        runner = FakeRunner()
        assert _run(tmp_path, runner).passed and runner.calls == ["pip-audit"]

    def test_main_prints_findings_and_returns_exit_code(self, root, capsys, monkeypatch):
        """
        @story US-SEC01-023
        In plain words: the command line entry prints the findings and returns 1 on a failed gate.
        """
        vuln = {"id": "PYSEC-9", "fix_versions": ["9.9"]}
        monkeypatch.setattr("scripts.gate_dependency_audit._run_tool", FakeRunner(pip=_pip([vuln])))
        assert main(["gate", str(root)]) == 1
        assert "PYSEC-9" in capsys.readouterr().out
