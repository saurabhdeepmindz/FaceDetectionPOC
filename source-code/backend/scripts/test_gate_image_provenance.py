"""
@file     scripts/test_gate_image_provenance.py
@module   Configuration and delivery
@description
  Tests of the image provenance gate.
  In plain words: an image with the pipeline build id and a reviewed commit passes; an image without
  them, or with made-up values, is refused.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/test_gate_image_provenance.py
@lld-synced v0.1
@status   built
@story    US-SEC01-024
@subtask  ST-SEC01-024-BE-03
"""
import json

import pytest

from scripts.gate_image_provenance import BUILD_ID_LABEL, COMMIT_LABEL, ImageProvenanceGate, main

GOOD = {BUILD_ID_LABEL: "build-1234", COMMIT_LABEL: "a" * 40}


class TestGateImageProvenance:
    """
    @class TestGateImageProvenance
    @story US-SEC01-024
    @subtask ST-SEC01-024-BE-03
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    @pytest.mark.security
    def test_tc_sec01_024_s03(self, tmp_path):
        """
        @tc TC-SEC01-024-S03
        @story US-SEC01-024
        @ac AC-SEC01-024-03
        In plain words: an image built outside the pipeline (no build id, no reviewed commit) is not
        released; an image with both is.
        """
        gate = ImageProvenanceGate()
        assert gate.verify(GOOD) == []
        assert len(gate.verify({COMMIT_LABEL: "a" * 40})) == 1
        assert len(gate.verify({BUILD_ID_LABEL: "build-1"})) == 1
        assert len(gate.verify({})) == 2 and len(gate.verify(None)) == 1
        labels = tmp_path / "labels.json"
        labels.write_text(json.dumps({}), encoding="utf-8")
        assert main(["gate", str(labels)]) == 1
        labels.write_text(json.dumps(GOOD), encoding="utf-8")
        assert main(["gate", str(labels)]) == 0

    def test_made_up_values_are_refused(self):
        """
        @tc -
        @story US-SEC01-024
        @ac AC-SEC01-024-03
        In plain words: a label that is empty, a short commit or a build id with odd characters is refused.
        """
        gate = ImageProvenanceGate()
        for build_id, commit in (("", "a" * 40), ("b 1", "a" * 40), ("b1", "abc"), ("b1", "G" * 40), (5, "a" * 40)):
            assert gate.verify({BUILD_ID_LABEL: build_id, COMMIT_LABEL: commit}) != []

    def test_missing_labels_file_fails(self, tmp_path):
        """
        @tc -
        @story US-SEC01-024
        @ac AC-SEC01-024-03
        In plain words: no labels file given or found means the image is not released.
        """
        assert main(["gate"]) == 1
        assert main(["gate", str(tmp_path / "none.json")]) == 1
