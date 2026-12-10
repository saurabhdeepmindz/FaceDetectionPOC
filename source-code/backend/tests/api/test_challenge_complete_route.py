"""
@file     tests/api/test_challenge_complete_route.py
@module   Device API: live person
@description
  Tests of the head-turn challenge through the app: the 422 answer with the challenge, the complete route, its guard and its checked body.
  In plain words: verify answers a borderline burst with a token; the token and new photos finish the call; a wrong body or key is refused.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.2.md
@pseudo-source none (R106)
@lld-synced v0.2
@status   built
@story    US-API03-018
@subtask  ST-API03-018-BE-12
@contract C-API03-03
"""

import pytest
from starlette.testclient import TestClient

from apps.recognition_api.dependencies.pipeline_dependency import PipelineDependency
from apps.recognition_api.main import create_app
from apps.recognition_api.schemas.liveness.challenge_complete_request_schema import ChallengeCompleteRequest
from libs.common import InvalidRequestException, Principal, UnauthorizedException
from libs.pipeline import HeadTurnRequiredException
from tests.api.test_verify_identify_contract import IDENTIFY, VERIFY
from tests.security.helpers.memory_rate_limiter import limiter, tenant_gate

TOKEN = "tok-" + "z" * 20
BODY = {"challenge_token": TOKEN, "frames": ["QUJD", "REVG", "R0hJ"]}
KEY = Principal("key", "fdk_abc", "tenant-a", None, frozenset({"verify", "recognize"}))


class Guard:
    async def __call__(self, request):
        if request.headers.get("X-API-Key") != "good":
            raise UnauthorizedException("no")
        return KEY


class Pipeline:
    def __init__(self, call="verify", result=None):
        self.call, self.result, self.sent = call, result or (VERIFY if call == "verify" else IDENTIFY), []

    async def complete(self, tenant_id, key_id, token, photos):
        self.sent.append((tenant_id, key_id, token, photos))
        return {"call": self.call, "group_id": "site-1", "result": self.result}

    async def verify(self, command):
        raise HeadTurnRequiredException(TOKEN, "turn_left", 9.0, 35, "Turn your head slightly to your left while the photos are taken.")


def client(pipe=None, guard=True, installed=True):
    app = create_app()
    pipe = pipe or Pipeline()
    if guard:
        app.state.verify_guard = Guard()
        app.state.rate_limiter, app.state.tenant_gate = limiter(), tenant_gate()
    if installed:
        app.state.pipelines = PipelineDependency(verify=pipe, complete=pipe)
    return TestClient(app, base_url="https://testserver"), pipe


def post(c, body=BODY, key="good"):
    return c.post("/v1/faces/challenge-complete", json=body, headers={"X-API-Key": key})


class TestChallengeCompleteRoute:
    def test_verify_answers_a_borderline_burst_with_the_challenge_in_details(self):
        """@tc TC-API03-018-P21"""
        c, _ = client()
        response = c.post("/v1/faces/verify", json={"external_user_id": "E-1", "group_id": "site-1", "frames": ["QUJD", "REVG"]}, headers={"X-API-Key": "good"})
        error = response.json()["error"]
        assert response.status_code == 422 and error["code"] == "HEAD_TURN_CHALLENGE_REQUIRED" and response.json()["outcome"] == "error"
        assert error["details"] == {"challenge_token": TOKEN, "direction": "turn_left", "required_yaw_change_deg": 9.0, "expires_in_seconds": 35,
                                    "instruction": "Turn your head slightly to your left while the photos are taken.", "complete_route": "/v1/faces/challenge-complete"}

    def test_a_verify_is_finished_with_the_verify_reply(self):
        """@tc TC-API03-018-P22"""
        c, pipe = client()
        response = post(c)
        assert response.status_code == 200 and response.json()["outcome"] == "matched" and response.headers["Cache-Control"] == "no-store"
        assert pipe.sent == [("tenant-a", "fdk_abc", TOKEN, ("QUJD", "REVG", "R0hJ"))]

    def test_an_identify_is_finished_with_the_identify_reply(self):
        """@tc TC-API03-018-P23"""
        c, _ = client(Pipeline("identify"))
        response = post(c)
        assert response.status_code == 200 and response.json()["data"]["matched"] is True and "candidates" in response.json()["data"] and response.json()["data"]["result"]["decision"] == "matched"

    def test_no_key_is_401_and_nothing_runs(self):
        """@tc TC-API03-018-S23"""
        c, pipe = client()
        assert post(c, key="bad").status_code == 401 and pipe.sent == []

    def test_no_pipeline_installed_is_503(self):
        """@tc TC-API03-018-S24"""
        c, _ = client(installed=False)
        assert post(c).status_code == 503

    def test_the_tenant_comes_from_the_key_and_a_tenant_or_group_in_the_body_is_refused(self):
        """@tc TC-API03-018-S25"""
        c, pipe = client()
        for extra in ({"tenant_id": "other"}, {"group_id": "g9"}, {"external_user_id": "E-9"}, {"threshold": 0.1}):
            assert post(c, {**BODY, **extra}).status_code == 400
        assert pipe.sent == []

    def test_a_body_that_is_not_json_is_400(self):
        """@tc TC-API03-018-S26"""
        c, _ = client()
        response = c.post("/v1/faces/challenge-complete", content=b"nope", headers={"X-API-Key": "good", "Content-Type": "application/json"})
        assert response.status_code == 400


class TestChallengeCompleteRequest:
    def test_a_good_body_becomes_the_command(self):
        """@tc TC-API03-018-P24"""
        command = ChallengeCompleteRequest.from_body(BODY).to_command("tenant-a", "fdk_abc")
        assert (command.tenant_id, command.key_id, command.token, command.photos) == ("tenant-a", "fdk_abc", TOKEN, ("QUJD", "REVG", "R0hJ"))

    @pytest.mark.parametrize("body", [
        {"frames": ["QUJD", "REVG"]},                                           # no token
        {"challenge_token": "short", "frames": ["QUJD", "REVG"]},               # token too short
        {"challenge_token": TOKEN + "!", "frames": ["QUJD", "REVG"]},           # not plain characters
        {"challenge_token": TOKEN, "frames": ["QUJD"]},                         # one photo
        {"challenge_token": TOKEN, "frames": ["QUJD"] * 6},                     # six photos
        {"challenge_token": TOKEN, "image": "QUJD"},                            # one image is not a burst
        {"challenge_token": TOKEN, "frames": ["QUJD", "REVG"], "ir_image": "QUJD"},
        {"challenge_token": TOKEN, "frames": ["QUJD", "REVG"], "challenge_id": "c" * 20},
        {"challenge_token": int("1" * 20), "frames": ["QUJD", "REVG"]},
    ])
    def test_a_bad_body_is_refused_with_field_names_only(self, body):
        """@tc TC-API03-018-S27"""
        with pytest.raises(InvalidRequestException):
            ChallengeCompleteRequest.from_body(body).to_command("tenant-a", "fdk_abc")
