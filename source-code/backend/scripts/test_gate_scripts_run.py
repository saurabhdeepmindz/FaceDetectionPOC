"""
@file     scripts/test_gate_scripts_run.py
@module   Configuration and delivery
@description
  Each pipeline gate is started as a plain script from the repository root, the way the Jenkinsfile starts it,
  with no PYTHONPATH.
  In plain words: proves a gate starts and answers (pass or fail) without any set-up by the caller.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/test_gate_scripts_run.py
@lld-synced v0.1
@status   built
@story    US-SEC01-023
@subtask  ST-SEC01-023-BE-01
"""
import os
import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
SCRIPTS = "backend/scripts"
TOKEN_LINE = "password" + " = " + "Zq8vTn4LpXw29"  # built in two pieces so this file is not a hit itself


def _run(script: str, *args: str) -> subprocess.CompletedProcess:
    env = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}
    env["PATH"] = ""  # no outside tool can be found: the gates must fail cleanly, not crash
    return subprocess.run([sys.executable, f"{SCRIPTS}/{script}", *args], cwd=REPO, env=env,
                          capture_output=True, text=True, timeout=120, check=False)


def _clean_folder(tmp_path: Path) -> Path:
    (tmp_path / "ok.py").write_text("VALUE = 1\n", encoding="utf-8")
    (tmp_path / "run.log").write_text("INFO started\n", encoding="utf-8")
    return tmp_path


class TestGateScriptsRun:
    """
    @class TestGateScriptsRun
    @story US-SEC01-023
    @subtask ST-SEC01-023-BE-01
    In plain words: every gate starts from the repository root as a script and ends with a clean exit code.
    """

    @pytest.mark.parametrize(("script", "expected"), [
        ("gate_secrets_scan.py", 0), ("gate_static_rules.py", 0), ("gate_log_scan.py", 0),
        ("gate_lock_files.py", 1), ("gate_dependency_audit.py", 1), ("gate_locked_install.py", 1),
        ("gate_sbom.py", 1), ("gate_image_provenance.py", 1), ("gate_pipeline_settings.py", 1),
    ])
    def test_gate_starts_as_plain_script(self, script, expected, tmp_path):
        """
        @tc -
        @story US-SEC01-023
        In plain words: no import error and no crash; the exit code is the gate's answer (0 pass, 1 fail).
        """
        target = str(_clean_folder(tmp_path))
        argument = {"gate_sbom.py": "not a safe name!", "gate_image_provenance.py": str(tmp_path / "none.json"),
                    "gate_pipeline_settings.py": str(tmp_path / "none.json")}.get(script, target)
        done = _run(script, argument)
        assert "Traceback" not in done.stderr and "ModuleNotFoundError" not in done.stderr, done.stderr
        assert done.returncode == expected, done.stdout + done.stderr

    @pytest.mark.security
    def test_secrets_scan_fails_on_a_secret_and_never_prints_it(self, tmp_path):
        """
        @tc -
        @story US-SEC01-023
        In plain words: a file with a password-shaped value fails the gate; the report names file and rule only.
        """
        (tmp_path / "settings.txt").write_text(TOKEN_LINE + "\n", encoding="utf-8")
        done = _run("gate_secrets_scan.py", str(tmp_path))
        assert done.returncode == 1 and "assigned-secret" in done.stdout and "Zq8vTn4LpXw29" not in done.stdout

    @pytest.mark.security
    def test_secrets_scan_skips_saved_test_reports_only(self, tmp_path):
        """
        @tc -
        @story US-SEC01-023
        In plain words: `docs/releases/**/test-results` is skipped; the same text anywhere else still fails.
        """
        report = tmp_path / "docs" / "releases" / "R1" / "sprints" / "S01" / "test-results" / "pytest"
        report.mkdir(parents=True)
        (report / "report.txt").write_text(TOKEN_LINE + "\n", encoding="utf-8")
        assert _run("gate_secrets_scan.py", str(tmp_path)).returncode == 0
        other = tmp_path / "src" / "test-results"
        other.mkdir(parents=True)
        (other / "report.txt").write_text(TOKEN_LINE + "\n", encoding="utf-8")
        assert _run("gate_secrets_scan.py", str(tmp_path)).returncode == 1
