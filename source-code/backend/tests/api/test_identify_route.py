"""
@file     tests/api/test_identify_route.py
@module   Device API: recognition
@description
  Tests of the identify route through the app.
  In plain words: a device key sees the decision and the match; an administrator-scope key also sees the ranked list; no guard or pipeline is 503.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/tests/api/test_identify_route.py
@lld-synced v0.1
@status   built
@story    US-API02-003
@subtask  ST-API02-003-BE-01
"""

from starlette.testclient import TestClient

from apps.recognition_api.dependencies.pipeline_dependency import PipelineDependency
from apps.recognition_api.main import create_app
from libs.common import Principal, UnauthorizedException
from tests.api.test_verify_identify_contract import IDENTIFY
from tests.security.helpers.memory_rate_limiter import limiter, tenant_gate

BODY = {"group_id": "g1", "frames": ["QUJD", "REVG"]}


def principal(scopes):
    return Principal("key", "fdk_abc", "t1", None, frozenset(scopes))


class Guard:
    def __init__(self, scopes) -> None:
        self.scopes = scopes

    async def __call__(self, request):
        if request.headers.get("X-API-Key") != "good":
            raise UnauthorizedException("no")
        return principal(self.scopes)


class Pipeline:
    def __init__(self) -> None:
        self.commands = []

    async def identify(self, command):
        self.commands.append(command)
        return IDENTIFY


def client(scopes=("identify",), guard=True, pipeline=True):
    app, pipe = create_app(), Pipeline()
    if guard:
        app.state.identify_guard = Guard(scopes)
        app.state.rate_limiter, app.state.tenant_gate = limiter(), tenant_gate()
    if pipeline:
        app.state.pipelines = PipelineDependency(identify=pipe)
    return TestClient(app, base_url="https://testserver"), pipe


def post(c, body=BODY, key="good"):
    return c.post("/v1/faces/identify", json=body, headers={"X-API-Key": key})


class TestIdentifyRoute:
    """
    @class TestIdentifyRoute
    @story US-API02-003
    @subtask ST-API02-003-BE-01
    In plain words: the tests of the identify route.
    """

    def test_device_key_sees_decision_and_match_not_the_list(self):
        """
        @tc TC-API02-003-S01
        @story US-API02-003
        """
        c, pipe = client()
        reply = post(c).json()
        assert reply["outcome"] == "matched" and reply["data"]["best_match"]["external_user_id"] == "E-1" and reply["data"]["candidates"] == []
        assert (pipe.commands[0].tenant_id, pipe.commands[0].group_id) == ("t1", "g1") and "E-2" not in str(reply)

    def test_admin_scope_sees_the_ranked_list_of_its_own_group(self):
        """
        @tc TC-API02-003-J01
        @story US-API02-003
        """
        c, _ = client(scopes=("identify", "admin"))
        names = [x["external_user_id"] for x in post(c).json()["data"]["candidates"]]
        assert names == ["E-1", "E-2"]

    def test_bad_body_key_and_missing_pieces(self):
        """
        @tc -
        @story US-API02-003
        """
        c, pipe = client()
        assert post(c, {**BODY, "top_k": 99}).status_code == 400 and post(c, {**BODY, "tenant_id": "x"}).status_code == 400
        assert post(c, key="bad").status_code == 401 and pipe.commands == []
        assert post(client(guard=False)[0]).status_code == 503 and post(client(pipeline=False)[0]).status_code == 503
