"""
@file     tests/security/test_image_upload.py
@module   Input handling
@description
  Security test of image upload: wrong type by content, oversize, unsafe name and damaged files are refused; a good image is used in memory and not stored.
  In plain words: every upload case of the test set goes through a real request and gets the outcome it must have.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_image_upload.py
@lld-synced v0.1
@status   built
@story    US-SEC01-008
@subtask  ST-SEC01-008-BE-04
@owasp   A03 AC-SEC-PLT-15
"""
import base64
import os
import tempfile
from pathlib import Path

import pytest
from fastapi import FastAPI
from pydantic import BaseModel
from starlette.testclient import TestClient

from apps.admin_api.presenters.error_presenter import ErrorPresenter as AdminPresenter
from apps.recognition_api.presenters.error_presenter import ErrorPresenter as RecognitionPresenter
from config.security_settings import SecuritySettings
from libs.ml_runtime.services.image_check_service import ImageCheckService
from tests.data.images.make_upload_test_set import INVALID, OK, TOO_LARGE, UploadTestSetBuilder
from tests.security.helpers.standard_error_check import problems

STATUS = {OK: 200, INVALID: 400, TOO_LARGE: 413}


class Upload(BaseModel):
    name: str
    image: str


def _app(presenter, held: list) -> FastAPI:
    app = FastAPI()
    presenter.register(app)
    service = ImageCheckService(SecuritySettings(environment="test"))

    @app.post("/upload")
    def upload(body: Upload) -> dict:
        checked = service.check(base64.b64decode(body.image), body.name)
        held.append(checked)  # held in memory for the next step only
        return {"kind": checked.kind, "width": checked.width, "height": checked.height}

    return app


class TestImageUpload:
    """
    @class TestImageUpload
    @story US-SEC01-008
    @subtask ST-SEC01-008-BE-04
    @owasp A03 AC-SEC-PLT-15
    In plain words: the upload set, sent as requests to both apps' error handling.
    """

    @pytest.mark.security
    @pytest.mark.parametrize("presenter", [AdminPresenter, RecognitionPresenter], ids=["admin", "recognition"])
    def test_each_case_refused_or_accepted_in_memory(self, presenter, tmp_path, monkeypatch):
        """
        @tc TC-SEC01-008-S01
        @story US-SEC01-008
        @ac AC-SEC01-008-01
        In plain words: wrong type by content, oversize (413), unsafe name and damaged images are refused with the
        standard error; a good image is accepted, held in memory, and not written anywhere.
        """
        builder = UploadTestSetBuilder()
        files = builder.build(tmp_path / "set")
        cases = builder.cases()
        assert len(cases) >= 40 and {c.outcome for c in cases} == {OK, INVALID, TOO_LARGE}
        held: list = []
        client = TestClient(_app(presenter, held), raise_server_exceptions=False)

        def refuse(*args, **kwargs):
            raise AssertionError("an upload was written to disk")

        # Build the requests first (reading the files is the test's own use of the disk), then watch the disk.
        requests = [(c, base64.b64encode(files[c.name].read_bytes()).decode()) for c in cases]
        for owner, name in ((tempfile, "NamedTemporaryFile"), (tempfile, "mkstemp"), (tempfile, "TemporaryFile"),
                            (tempfile, "SpooledTemporaryFile"), (Path, "write_bytes"), (Path, "write_text"), (os, "mkdir")):
            monkeypatch.setattr(owner, name, refuse)
        for case, encoded in requests:
            response = client.post("/upload", json={"name": case.declared_name, "image": encoded})
            assert response.status_code == STATUS[case.outcome], f"{case.name}: {response.status_code} {response.text[:200]}"
            if case.outcome == OK:
                assert response.json()["kind"] in {"png", "jpeg", "webp"}
            else:
                code = {INVALID: "INVALID_IMAGE", TOO_LARGE: "PAYLOAD_TOO_LARGE"}[case.outcome]
                assert response.json()["error"]["code"] == code, case.name
                sent = [case.declared_name] if len(case.declared_name) > 3 else []
                assert problems(response.status_code, response.headers["content-type"], response.json(), response.text, sent) == [], case.name
        assert len(held) == sum(1 for c in cases if c.outcome == OK)

    @pytest.mark.security
    def test_the_check_code_has_no_way_to_store_a_file(self):
        """
        @tc TC-SEC01-008-S01
        @story US-SEC01-008
        @ac AC-SEC01-008-01
        In plain words: the service and the result model never open, write or create a file or a temporary file.
        """
        root = Path(__file__).resolve().parents[2] / "libs" / "ml_runtime"
        text = "\n".join((root / p).read_text(encoding="utf-8") for p in ("services/image_check_service.py", "models/checked_image_model.py"))
        code = "\n".join(line for line in text.splitlines() if not line.lstrip().startswith(("#", '"', "@", "In plain")))
        for banned in ("open(", "tempfile", "write_bytes", "write_text", "os.makedirs", "shutil", "mkstemp", "Path("):
            assert banned not in code, banned

    @pytest.mark.security
    def test_the_upload_set_files_are_written_for_a_person_to_open(self, tmp_path):
        """
        @tc TC-SEC01-008-S01
        @story US-SEC01-008
        @ac AC-SEC01-008-01
        In plain words: build(folder) writes one file for every case, and the oversize one is over 12 MB.
        """
        files = UploadTestSetBuilder().build(tmp_path)
        assert len(files) == len(UploadTestSetBuilder().cases())
        assert files["one_byte_over_the_limit"].stat().st_size == 12 * 1024 * 1024 + 1
        assert files["exactly_the_limit_is_not_oversize"].stat().st_size == 12 * 1024 * 1024
