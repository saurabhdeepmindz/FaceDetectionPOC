"""
@file     scripts/test_gate_sbom.py
@module   Configuration and delivery
@description
  Tests of the SBOM gate.
  In plain words: checks that every release gets a parts list with versions, and that a missing or
  incomplete list stops the release.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/test_gate_sbom.py
@lld-synced v0.1
@status   built
@story    US-SEC01-023
@subtask  ST-SEC01-023-BE-04
"""
import json
from pathlib import Path

import pytest

from scripts.gate_sbom import SbomGate

GOOD = {
    "bomFormat": "CycloneDX",
    "components": [{"name": "fastapi", "version": "1.0.0"}, {"name": "starlette", "version": "2.0.0"}],
}


def _runner(bom: dict | None, code: int = 0):
    """A stand-in generator: gives `bom` as the text the real tool prints, returns `code`."""
    def run(component: str, cwd: Path) -> tuple[int, str]:
        return code, json.dumps(bom) if bom is not None else ""
    return run


class TestGateSbom:
    """
    @class TestGateSbom
    @story US-SEC01-023
    @subtask ST-SEC01-023-BE-04
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    @pytest.mark.security
    def test_tc_sec01_023_s04(self, tmp_path):
        """
        @tc TC-SEC01-023-S04
        @story US-SEC01-023
        @ac AC-SEC01-023-04
        In plain words: a release gets a component list with versions for back end and console, and a
        release whose list is missing or has an unversioned part is refused.
        """
        assert SbomGate(tmp_path, _runner(GOOD)).run("r1.0") == []
        for part in ("backend", "console"):
            written = json.loads((tmp_path / "build/sbom/r1.0" / part / "bom.json").read_text("utf-8"))
            assert all(c["version"] for c in written["components"])
        assert SbomGate(tmp_path, _runner(None)).run("r2") != []
        bad = {"bomFormat": "CycloneDX", "components": [{"name": "left-pad"}]}
        findings = SbomGate(tmp_path, _runner(bad)).run("r3")
        assert any("without a version: left-pad" in f for f in findings)

    def test_generator_failure_stops_the_gate(self, tmp_path):
        """
        @tc -
        @story US-SEC01-023
        @ac AC-SEC01-023-04
        In plain words: when the list generator itself fails, the gate fails.
        """
        findings = SbomGate(tmp_path, _runner(GOOD, code=2)).run("r4")
        assert len(findings) == 2 and all("stopped with code 2" in f for f in findings)

    def test_empty_or_wrong_format_is_refused(self, tmp_path):
        """
        @tc -
        @story US-SEC01-023
        @ac AC-SEC01-023-04
        In plain words: an empty list or one that is not in the CycloneDX format is refused.
        """
        assert any("empty" in f for f in SbomGate(tmp_path, _runner({"bomFormat": "CycloneDX"})).run("r5"))
        assert any("not a CycloneDX" in f for f in SbomGate(tmp_path, _runner({"x": 1})).run("r6"))

    def test_unsafe_release_name_is_refused(self, tmp_path):
        """
        @tc -
        @story US-SEC01-023
        @ac AC-SEC01-023-04
        In plain words: a release name that could leave the build folder is refused and nothing is written.
        """
        for name in ("../escape", "a/b", "", ".hidden", "x y"):
            assert SbomGate(tmp_path, _runner(GOOD)).run(name) != []
        assert not (tmp_path / "build").exists()
