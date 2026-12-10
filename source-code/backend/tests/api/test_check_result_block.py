"""
@file     tests/api/test_check_result_block.py
@module   Device API: terminal result
@description
  Tests of the result block in the verify and identify replies.
  In plain words: a match says recognised; a completed non-match is HTTP 200 and says why in words a terminal can show; no attendance field exists.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API05-012
@subtask  ST-API05-012-BE-03
"""
import pytest
from starlette.testclient import TestClient

from apps.recognition_api.dependencies.pipeline_dependency import PipelineDependency
from apps.recognition_api.main import create_app
from apps.recognition_api.presenters.check_result_presenter import CheckResultPresenter
from apps.recognition_api.schemas.recognition.check_result_schema import CheckResult
from libs.common import Principal, UnauthorizedException
from tests.api.test_verify_identify_contract import IDENTIFY, VERIFY
from tests.security.helpers.memory_rate_limiter import limiter, tenant_gate

KEY = Principal("key", "fdk_abc", "tenant-a", None, frozenset({"recognize"}))
ATTENDANCE = ("attendance", "shift", "late", "punch", "clock_in", "check_in", "payroll")


class Guard:
    async def __call__(self, request):
        if request.headers.get("X-API-Key") != "good":
            raise UnauthorizedException("no")
        return KEY


class Pipe:
    def __init__(self, verify=None, identify=None):
        self._v, self._i = verify, identify

    async def verify(self, command):
        return self._v

    async def identify(self, command):
        return self._i


def client(verify=VERIFY, identify=IDENTIFY):
    app = create_app()
    app.state.verify_guard = app.state.identify_guard = Guard()
    app.state.rate_limiter, app.state.tenant_gate = limiter(), tenant_gate()
    app.state.pipelines = PipelineDependency(verify=Pipe(verify=verify), identify=Pipe(identify=identify))
    return TestClient(app, base_url="https://testserver")


def data(c, path, body):
    r = c.post(path, json=body, headers={"X-API-Key": "good"})
    assert r.status_code == 200
    return r.json()["data"]


VERIFY_BODY = {"external_user_id": "E-100", "group_id": "site-1", "frames": ["QUJD", "REVG"]}
IDENTIFY_BODY = {"group_id": "g1", "frames": ["QUJD", "REVG"]}


class TestCheckResultBlock:
    def test_a_match_says_recognised_with_no_reason(self):
        """@tc TC-API05-012-P01"""
        block = data(client(), "/v1/faces/verify", VERIFY_BODY)["result"]
        assert block == {"decision": "matched", "reason": None, "message": "Recognised.", "hint": None}

    def test_a_verify_non_match_is_200_and_says_why(self):
        """@tc TC-API05-012-J01"""
        block = data(client({**VERIFY, "matched": False, "similarity": 0.1}), "/v1/faces/verify", VERIFY_BODY)["result"]
        assert block["decision"] == "not_matched" and block["reason"] == "BELOW_THRESHOLD" and block["message"] and block["hint"]

    def test_an_identify_non_match_says_no_one_in_the_group_matches(self):
        """@tc TC-API05-012-J02"""
        block = data(client(identify={**IDENTIFY, "matched": False}), "/v1/faces/identify", IDENTIFY_BODY)["result"]
        assert block["decision"] == "not_matched" and block["reason"] == "NO_MATCH_IN_GROUP"
        assert data(client(), "/v1/faces/identify", IDENTIFY_BODY)["result"]["decision"] == "matched"

    @pytest.mark.parametrize("path,body", [("/v1/faces/verify", VERIFY_BODY), ("/v1/faces/identify", IDENTIFY_BODY)])
    def test_no_attendance_field_exists_anywhere_in_a_reply(self, path, body):
        """@tc TC-API05-012-S01"""
        text = client().post(path, json=body, headers={"X-API-Key": "good"}).text.lower()
        assert not [word for word in ATTENDANCE if f'"{word}' in text]
        assert not [word for word in ATTENDANCE if word in CheckResult.model_fields]

    def test_the_block_is_closed_to_extra_fields(self):
        """@tc TC-API05-012-S02"""
        with pytest.raises(ValueError):
            CheckResult(decision="matched", message="x", late_mark=True)  # type: ignore[call-arg]
        assert CheckResultPresenter().present(False, "anything")["reason"] == "BELOW_THRESHOLD"
