"""
@file     scripts/test_privacy_proof.py
@module   Privacy
@description
  Tests of the privacy proof pack: every table is described, every proof names a file that exists, and the pack in the Docs folder is the current one.
  In plain words: a new table without a plain-words line fails; a proof that points at a missing test fails; an old pack fails.
@author   Deepmindz
@version  0.1.0
@lld      EPIC-API-07
@lld-synced v0.1
@status   built
@story    US-API07-013
@subtask  ST-API07-013-BE-02
"""
import re
from pathlib import Path

import pytest

from scripts.privacy_proof import KEPT, PROOFS, _tables, main, render

BACKEND = Path(__file__).resolve().parents[1]


class TestPrivacyProof:
    def test_every_table_is_described_in_plain_words(self):
        """@tc TC-API07-013-P01"""
        assert set(_tables()) - set(KEPT) == set(), "a table has no line in KEPT"
        assert "NOT DESCRIBED" not in render()

    def test_every_proof_names_a_test_file_that_exists(self):
        """@tc TC-API07-013-P02"""
        for _, proof in PROOFS:
            for name in re.findall(r"`([\w/.*-]+\.py)`", proof):
                if name.startswith(("libs", "apps", "tests", "config")):
                    assert list(BACKEND.glob(name)), f"missing proof file {name}"

    def test_the_pack_is_written(self, tmp_path):
        """@tc TC-API07-013-P03"""
        assert main(["x", str(tmp_path)]) == 0
        assert (tmp_path / "PRIVACY-PROOF-PACK.md").read_text(encoding="utf-8").startswith("# FaceDetectAPI privacy proof pack")

    def test_the_pack_in_the_documents_is_current(self):
        """@tc TC-API07-013-P04"""
        pack = BACKEND.parents[1] / "Docs" / "privacy" / "PRIVACY-PROOF-PACK.md"
        if not pack.exists():
            pytest.skip("the documents are not in this checkout")
        assert pack.read_text(encoding="utf-8") == render()
