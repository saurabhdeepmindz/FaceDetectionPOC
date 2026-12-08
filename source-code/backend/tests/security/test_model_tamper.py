"""
@file     tests/security/test_model_tamper.py
@module   Configuration and delivery
@description
  Configuration and delivery: trusted build chain and checked model files.
  In plain words: a model file that was changed is refused when it is fetched and again when the
  service starts; the approved file is accepted.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_model_tamper.py
@lld-synced v0.1
@status   built
@story    US-SEC01-024
@subtask  ST-SEC01-024-BE-06
"""
import hashlib
import json
from pathlib import Path

import pytest

from libs.ml_runtime import ModelIntegrityException, ModelIntegrityService
from scripts.fetch_models import ModelFetchScript

APPROVED = b"synthetic-approved-model-bytes"
CHANGED = b"synthetic-approved-model-bytes-with-a-hidden-change"
BASE = "https://models.example.test/approved"


def _folder(tmp_path: Path) -> tuple[Path, Path]:
    models = tmp_path / "models"
    models.mkdir()
    manifest = models / "models.manifest.json"
    entry = {"file": "face.onnx", "sha256": hashlib.sha256(APPROVED).hexdigest()}
    manifest.write_text(json.dumps({"models": [entry]}), encoding="utf-8")
    return manifest, models


def _serving(payload: bytes):
    def fetch(url: str, dest: Path) -> None:
        dest.write_bytes(payload)
    return fetch


class TestModelTamper:
    """
    @class TestModelTamper
    @story US-SEC01-024
    @subtask ST-SEC01-024-BE-06
    @owasp A08 AC-SEC-PLT-44
    In plain words: a changed model file is refused at fetch and at start; an approved one is accepted.
    """

    @pytest.mark.security
    def test_changed_model_refused_at_fetch_and_start(self, tmp_path):
        """
        @tc TC-SEC01-024-S04
        @story US-SEC01-024
        @ac AC-SEC01-024-04
        In plain words: the fetch script keeps an approved file and drops a changed one; when a kept
        file is changed afterwards, or an unlisted model file is dropped in, the start-up check refuses it.
        """
        manifest, models = _folder(tmp_path)
        # At fetch: a changed file is refused and never reaches the models folder.
        findings = ModelFetchScript(manifest, models, BASE, _serving(CHANGED)).run()
        assert findings and "differs" in findings[0]
        assert not (models / "face.onnx").exists()
        # At fetch: the approved file is accepted and kept; the start-up check passes.
        assert ModelFetchScript(manifest, models, BASE, _serving(APPROVED)).run() == []
        assert ModelIntegrityService(manifest, models).verify_all() == ["face.onnx"]
        # At start: the same file changed on disk is refused.
        (models / "face.onnx").write_bytes(CHANGED)
        with pytest.raises(ModelIntegrityException, match="differs"):
            ModelIntegrityService(manifest, models).verify_all()
        # At start: a model file nobody approved is refused too.
        (models / "face.onnx").write_bytes(APPROVED)
        (models / "extra.onnx").write_bytes(APPROVED)
        with pytest.raises(ModelIntegrityException, match="not in the manifest"):
            ModelIntegrityService(manifest, models).verify_all()
