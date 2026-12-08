"""
@file     scripts/test_gate_pipeline_settings.py
@module   Configuration and delivery
@description
  Tests of the pipeline settings gate.
  In plain words: checks that weak pipeline settings (open main line, self-release, shared runners,
  secrets in the repository) fail the gate and the agreed settings pass.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/test_gate_pipeline_settings.py
@lld-synced v0.1
@status   built
@story    US-SEC01-024
@subtask  ST-SEC01-024-BE-02
"""
import copy
import json

import pytest

from scripts.gate_pipeline_settings import DEFAULT_EXPORT, PipelineSettingsGate, main

GOOD = {
    "main_line": {"protected": True, "force_push_allowed": False, "review_required": True,
                  "required_approvals": 1, "author_can_release_alone": False},
    "runners": {"isolated": True},
    "secrets": {"store": "secret-service", "held_in_repository": False},
}


def _weak(section: str, key: str, value) -> dict:
    export = copy.deepcopy(GOOD)
    export[section][key] = value
    return export


class TestGatePipelineSettings:
    """
    @class TestGatePipelineSettings
    @story US-SEC01-024
    @subtask ST-SEC01-024-BE-02
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    @pytest.mark.security
    def test_tc_sec01_024_s02(self, tmp_path):
        """
        @tc TC-SEC01-024-S02
        @story US-SEC01-024
        @ac AC-SEC01-024-02
        In plain words: each weak setting fails the gate by itself, a missing setting fails it, and the
        agreed settings (and the committed export file) pass.
        """
        gate = PipelineSettingsGate()
        assert gate.verify(GOOD) == []
        weak = [("main_line", "protected", False), ("main_line", "review_required", False),
                ("main_line", "author_can_release_alone", True), ("main_line", "force_push_allowed", True),
                ("main_line", "required_approvals", 0), ("runners", "isolated", False),
                ("secrets", "held_in_repository", True), ("secrets", "store", "env-file")]
        for section, key, value in weak:
            assert len(gate.verify(_weak(section, key, value))) == 1, (section, key)
        assert gate.verify({}) != [] and gate.verify(None) != []
        committed = tmp_path / "e.json"
        committed.write_text(json.dumps(_weak("runners", "isolated", False)), encoding="utf-8")
        assert main(["gate", str(committed)]) == 1
        assert main(["gate", str(DEFAULT_EXPORT)]) == 0

    def test_unreadable_export_fails(self, tmp_path):
        """
        @tc -
        @story US-SEC01-024
        @ac AC-SEC01-024-02
        In plain words: a missing or broken export file fails the gate instead of passing silently.
        """
        assert main(["gate", str(tmp_path / "absent.json")]) == 1
