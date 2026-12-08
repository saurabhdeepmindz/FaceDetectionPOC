"""
@file     libs/ml_runtime/services/test_model_integrity_service.py
@module   Configuration and delivery
@description
  Tests of the model integrity check.
  In plain words: plants a small fake model file with its approved fingerprint, then changes it and
  checks that the changed file is refused at fetch and at start-up.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/ml_runtime/services/test_model_integrity_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-024
@subtask  ST-SEC01-024-BE-04
"""
import hashlib
import json

import pytest

from libs.ml_runtime.errors.model_integrity_exception import ModelIntegrityException
from libs.ml_runtime.services.model_integrity_service import DEFAULT_MANIFEST, ModelIntegrityService


def _plant(tmp_path, content=b"synthetic-model-bytes"):
    (tmp_path / "face.onnx").write_bytes(content)
    entry = {"file": "face.onnx", "sha256": hashlib.sha256(content).hexdigest()}
    (tmp_path / "models.manifest.json").write_text(json.dumps({"models": [entry]}), encoding="utf-8")
    return ModelIntegrityService(tmp_path / "models.manifest.json")


class TestModelIntegrityService:
    """
    @class TestModelIntegrityService
    @story US-SEC01-024
    @subtask ST-SEC01-024-BE-04
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    @pytest.mark.security
    def test_tc_sec01_024_s04(self, tmp_path):
        """
        @tc TC-SEC01-024-S04
        @story US-SEC01-024
        @ac AC-SEC01-024-04
        In plain words: a model file whose bytes were changed is refused after fetch (verify_file) and
        at start-up (verify_all); the untouched file is accepted.
        """
        service = _plant(tmp_path)
        service.verify_file(tmp_path / "face.onnx")
        assert service.verify_all() == ["face.onnx"]
        (tmp_path / "face.onnx").write_bytes(b"synthetic-model-bytes-tampered")
        with pytest.raises(ModelIntegrityException, match="differs"):
            service.verify_file(tmp_path / "face.onnx")
        with pytest.raises(ModelIntegrityException, match="differs"):
            service.verify_all()

    def test_unlisted_and_missing_files_are_refused(self, tmp_path):
        """
        @tc -
        @story US-SEC01-024
        @ac AC-SEC01-024-04
        In plain words: a model file nobody approved, or an approved file that is gone, is refused.
        """
        service = _plant(tmp_path)
        (tmp_path / "extra.onnx").write_bytes(b"x")
        with pytest.raises(ModelIntegrityException, match="not in the manifest"):
            service.verify_file(tmp_path / "extra.onnx")
        with pytest.raises(ModelIntegrityException, match="not in the manifest"):
            service.verify_all()
        (tmp_path / "extra.onnx").unlink()
        (tmp_path / "face.onnx").unlink()
        with pytest.raises(ModelIntegrityException, match="cannot be read"):
            service.verify_all()

    def test_bad_manifest_is_refused(self, tmp_path):
        """
        @tc -
        @story US-SEC01-024
        @ac AC-SEC01-024-04
        In plain words: a missing or broken manifest means no model is trusted.
        """
        service = ModelIntegrityService(tmp_path / "models.manifest.json")
        with pytest.raises(ModelIntegrityException, match="manifest"):
            service.verify_all()
        (tmp_path / "models.manifest.json").write_text("{not json", encoding="utf-8")
        with pytest.raises(ModelIntegrityException, match="manifest"):
            service.verify_file(tmp_path / "face.onnx")

    def test_shipped_manifest_is_readable(self):
        """
        @tc -
        @story US-SEC01-024
        @ac AC-SEC01-024-04
        In plain words: the manifest that ships with the code is valid and lists its models as a list.
        """
        assert isinstance(json.loads(DEFAULT_MANIFEST.read_text(encoding="utf-8"))["models"], list)
