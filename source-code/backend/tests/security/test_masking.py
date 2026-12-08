"""
@file     tests/security/test_masking.py
@module   Audit and logging
@description
  one case per sensitive field.
  In plain words: one case per sensitive field, for a reply and for a log line.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_masking.py
@lld-synced v0.1
@status   built
@story    US-SEC01-017
@subtask  ST-SEC01-017-BE-05
"""

import io
import logging

import pytest
from fastapi import FastAPI
from starlette.testclient import TestClient

from apps.admin_api.presenters.base_presenter import BasePresenter as AdminPresenter
from apps.recognition_api.presenters.base_presenter import BasePresenter as RecognitionPresenter
from libs.observability import LogMaskingService

FIELDS = ["face_template", "api_key_secret", "password_hash", "mfa_secret", "access_token",
          "refresh_token", "session_token"]
VALUE = "synthetic-sensitive-value-0042"


def _app(presenter, field):
    app = FastAPI()
    record = {"id": "e-1", "status": "active", field: VALUE, "detail": {field: VALUE, "ok": True}}

    @app.get("/thing")
    def thing():
        return presenter().present(record, ["id", "status", field, "detail"])

    return TestClient(app)


class TestMasking:
    """
    @class TestMasking
    @story US-SEC01-017
    @subtask ST-SEC01-017-BE-05
    In plain words: a sensitive field never leaves in a reply and never reaches a log line.
    """

    @pytest.mark.parametrize("presenter", [RecognitionPresenter, AdminPresenter])
    @pytest.mark.parametrize("field", FIELDS)
    def test_response_leaves_out_field(self, presenter, field):
        """
        @tc TC-SEC01-017-S01
        @story US-SEC01-017
        @ac AC-SEC01-017-01
        In plain words: even when a route lists a sensitive field, the reply from the real app does not carry it, at any depth.
        """
        reply = _app(presenter, field).get("/thing")
        assert reply.status_code == 200
        assert VALUE not in reply.text and field not in reply.text
        assert reply.json()["id"] == "e-1" and reply.json()["detail"] == {"ok": True}

    @pytest.mark.parametrize("field", FIELDS)
    def test_log_masks_field(self, field):
        """
        @tc TC-SEC01-017-S01
        @story US-SEC01-017
        @ac AC-SEC01-017-01
        In plain words: a sensitive field given to the logger (as a dict, as text or as an extra) shows only `***`.
        """
        stream = io.StringIO()
        handler = logging.StreamHandler(stream)
        handler.addFilter(LogMaskingService())
        log = logging.getLogger(f"masking-s01-{field}")
        log.propagate = False
        log.addHandler(handler)
        log.warning("payload %s", {field: VALUE, "id": "e-1"})
        log.warning("text %s=%s", field, VALUE)
        log.warning("extra", extra={field: VALUE})
        out = stream.getvalue()
        assert VALUE not in out and "***" in out and "e-1" in out
