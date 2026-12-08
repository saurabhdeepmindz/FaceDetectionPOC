"""
@file     scripts/test_jenkinsfile.py
@module   Configuration and delivery
@description
  Checks the pipeline file `Jenkinsfile`: the stages, their order, that no stage can fail quietly and
  that no secret is written in it.
  In plain words: reads the pipeline file and proves it runs every gate of the story in the agreed
  order, that a failed gate stops the release, and that it holds no password or key.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source none (helper test of the card ST-SEC01-023-BE-05; the card has no pseudo-code)
@lld-synced v0.1
@status   built
@story    US-SEC01-023, US-SEC01-024, US-SEC01-028
@subtask  ST-SEC01-023-BE-05
"""
import re
from pathlib import Path

import pytest

JENKINSFILE = Path(__file__).resolve().parents[2] / "Jenkinsfile"
SCRIPTS = Path(__file__).resolve().parent
# Gate scripts that belong to other cards of this sprint and may not be written yet.
PLANNED_SCRIPTS = {"gate_dependency_audit.py", "gate_log_scan.py", "run_security_suite.py"}

ORDER = [
    "Structure check", "Static rules", "Secrets scan", "Dependency audit", "Lock files", "Locked install",
    "Tests", "Security suite", "Log scan", "SBOM", "Image scan", "Image build", "Pipeline settings",
]
SILENCERS = ("catchError", "|| true", "unstable", "ignoreFailure", "returnStatus", "allowFailure", "set +e")


def _text() -> str:
    return JENKINSFILE.read_text(encoding="utf-8")


def _stages() -> dict[str, str]:
    """Stage name -> its text, in file order."""
    parts = re.split(r"stage\('([^']+)'\)", _text())
    return {parts[i]: parts[i + 1] for i in range(1, len(parts), 2)}


class TestJenkinsfile:
    """
    @class TestJenkinsfile
    @story US-SEC01-023, US-SEC01-024, US-SEC01-028
    @subtask ST-SEC01-023-BE-05
    In plain words: the pipeline file runs every gate in order, stops on a failure and holds no secret.
    """

    def test_stages_run_in_the_agreed_order(self):
        """
        @tc -
        @story US-SEC01-023
        In plain words: structure, static rules, secrets, audit, lock files, locked install, tests,
        security suite, log scan, SBOM, image scan, image build, pipeline settings; in that order.
        """
        assert list(_stages()) == ORDER

    @pytest.mark.security
    def test_a_failed_stage_cannot_pass_quietly(self):
        """
        @tc TC-SEC01-023-S01
        @story US-SEC01-023
        @ac AC-SEC01-023-01
        In plain words: the secrets scan stage runs the gate and nothing in the file lets any stage
        carry on after a failure.
        """
        text = _text()
        assert "gate_secrets_scan.py" in _stages()["Secrets scan"]
        assert [word for word in SILENCERS if word in text] == []

    @pytest.mark.security
    def test_audit_lock_and_sbom_gates_are_wired(self):
        """
        @tc TC-SEC01-023-S02, TC-SEC01-023-S03, TC-SEC01-023-S04
        @story US-SEC01-023
        In plain words: the dependency audit, the lock file check and the component list each run their
        gate script; the SBOM is kept per release.
        """
        stages = _stages()
        assert "gate_dependency_audit.py" in stages["Dependency audit"]
        assert "gate_lock_files.py" in stages["Lock files"]
        assert "gate_sbom.py" in stages["SBOM"]
        assert "RELEASE" in stages["SBOM"]
        assert "build/sbom" in _text()

    @pytest.mark.security
    def test_install_is_locked_and_security_suite_is_saved(self):
        """
        @tc TC-SEC01-024-S01
        @story US-SEC01-024
        @ac AC-SEC01-024-01
        In plain words: packages are installed from the lock file with hashes; the security suite runs
        under its marker and its result is kept.
        """
        stages = _stages()
        assert "gate_locked_install.py" in stages["Locked install"]
        assert "-m security" in stages["Security suite"]
        assert "test-results/security" in stages["Security suite"]
        assert "archiveArtifacts" in _text()

    @pytest.mark.security
    def test_image_carries_the_build_id_and_the_reviewed_commit(self):
        """
        @tc TC-SEC01-024-S03
        @story US-SEC01-024
        @ac AC-SEC01-024-03
        In plain words: the release image is built with the two provenance labels from the pipeline.
        """
        build = _stages()["Image build"]
        assert "fdapi.pipeline.build-id=$BUILD_TAG" in build
        assert "fdapi.reviewed-commit=$GIT_COMMIT" in build
        assert "gate_image_provenance.py" in build
        assert "gate_pipeline_settings.py" in _stages()["Pipeline settings"]

    @pytest.mark.security
    def test_no_secret_is_written_in_the_file(self):
        """
        @tc TC-SEC01-023-S01
        @story US-SEC01-023
        @ac AC-SEC01-023-01
        In plain words: the file holds no password, key or token; secrets come from the secret service
        by name only.
        """
        text = _text()
        assert not re.search(r"(?i)(password|secret|token|apikey|api_key)\s*[:=]\s*['\"][^'\"$]{4,}", text)
        assert not re.search(r"AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY", text)
        assert "echo $" not in text

    def test_every_script_it_calls_exists_or_is_planned(self):
        """
        @tc -
        @story US-SEC01-023
        In plain words: each gate script named in the file is a real script of this sprint.
        """
        named = set(re.findall(r"backend/scripts/([A-Za-z0-9_]+\.py)", _text()))
        known = {p.name for p in SCRIPTS.glob("*.py")} | PLANNED_SCRIPTS
        assert named, "the pipeline calls no gate script"
        assert named <= known, sorted(named - known)
