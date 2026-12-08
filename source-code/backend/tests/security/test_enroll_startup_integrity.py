"""
@file     tests/security/test_enroll_startup_integrity.py
@module   Device API: enrolment
@description
  The device API does not start with a tampered or unlisted model file.
  In plain words: the model files are checked against their recorded checksums before the first request; a change keeps the service from becoming ready.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/tests/security/test_enroll_startup_integrity.py
@lld-synced v0.1
@status   built
@story    US-API01-011
@subtask  ST-API01-011-BE-02
@owasp   A08 AC-SEC-API-01-13
"""
import hashlib
import json

import pytest
from starlette.testclient import TestClient

from apps.recognition_api.main import create_app
from libs.ml_runtime import ModelIntegrityException, ModelIntegrityService

APPROVED = b"synthetic-approved-model-bytes"


def _models(tmp_path, content=APPROVED, listed=True, extra=False):
    folder = tmp_path / "models"
    folder.mkdir()
    entries = [{"file": "face.onnx", "sha256": hashlib.sha256(APPROVED).hexdigest()}] if listed else []
    (folder / "models.manifest.json").write_text(json.dumps({"models": entries}), encoding="utf-8")
    (folder / "face.onnx").write_bytes(content)
    if extra:
        (folder / "other.onnx").write_bytes(b"not approved")
    return ModelIntegrityService(folder / "models.manifest.json", folder)


def _start(integrity):
    with TestClient(create_app(integrity=integrity), base_url="https://testserver") as client:
        return client.get("/health/live").status_code


class TestStartupIntegrity:
    """
    @class TestStartupIntegrity
    @story US-API01-011
    @subtask ST-API01-011-BE-02
    @owasp A08 AC-SEC-API-01-13
    In plain words: an approved model starts the service; a changed, unlisted or extra model file does not.
    """

    @pytest.mark.security
    def test_tampered_model_not_ready(self, tmp_path):
        """
        @tc TC-API01-011-S01
        @story US-API01-011
        @owasp A08 AC-SEC-API-01-13
        """
        with pytest.raises(ModelIntegrityException):
            _start(_models(tmp_path, content=b"changed after approval"))

    def test_a_model_file_the_manifest_does_not_list_stops_the_start(self, tmp_path):
        """
        @tc -
        @story US-API01-011
        """
        with pytest.raises(ModelIntegrityException):
            _start(_models(tmp_path, listed=False))

    def test_an_extra_unlisted_file_beside_an_approved_one_stops_the_start(self, tmp_path):
        """
        @tc -
        @story US-API01-011
        """
        with pytest.raises(ModelIntegrityException):
            _start(_models(tmp_path, extra=True))

    def test_an_approved_model_starts_and_answers(self, tmp_path):
        """
        @tc -
        @story US-API01-011
        """
        assert _start(_models(tmp_path)) == 200

    def test_the_default_check_runs_against_the_recorded_manifest(self):
        """
        @tc -
        @story US-API01-011
        """
        assert _start(None) == 200
