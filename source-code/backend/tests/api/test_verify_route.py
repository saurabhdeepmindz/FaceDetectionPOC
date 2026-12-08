"""
@file     tests/api/test_verify_route.py
@module   Device API: recognition
@description
  Tests of the verify route through the app.
  In plain words: a key verifies a person; a non-match is 200; no guard or pipeline is 503; the tenant comes from the key.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/tests/api/test_verify_route.py
@lld-synced v0.1
@status   built
@story    US-API02-001
@subtask  ST-API02-001-BE-04
"""

from starlette.testclient import TestClient

from apps.recognition_api.dependencies.pipeline_dependency import PipelineDependency
from apps.recognition_api.main import create_app
from libs.common import Principal, UnauthorizedException
from tests.api.test_verify_identify_contract import VERIFY
from tests.security.helpers.memory_rate_limiter import limiter, tenant_gate

BODY = {"external_user_id": "E-100", "group_id": "site-1", "frames": ["QUJD", "REVG"]}
KEY = Principal("key", "fdk_abc", "tenant-a", None, frozenset({"verify"}))


class Guard:
    async def __call__(self, request):
        if request.headers.get("X-API-Key") != "good":
            raise UnauthorizedException("no")
        return KEY


class Pipeline:
    def __init__(self, result) -> None:
        self.result, self.commands = result, []

    async def verify(self, command):
        self.commands.append(command)
        return self.result


def client(result=VERIFY, guard=True, pipeline=True):
    app = create_app()
    pipe = Pipeline(result)
    if guard:
        app.state.verify_guard = Guard()
        app.state.rate_limiter, app.state.tenant_gate = limiter(), tenant_gate()
    if pipeline:
        app.state.pipelines = PipelineDependency(verify=pipe)
    return TestClient(app, base_url="https://testserver"), pipe


def post(c, body=BODY, key="good"):
    return c.post("/v1/faces/verify", json=body, headers={"X-API-Key": key})


class TestVerifyRoute:
    """
    @class TestVerifyRoute
    @story US-API02-001
    @subtask ST-API02-001-BE-04
    In plain words: the tests of the verify route.
    """

    def test_match_is_200_with_the_contract_reply(self):
        """
        @tc TC-API02-001-P01
        @story US-API02-001
        """
        c, pipe = client()
        response = post(c)
        assert response.status_code == 200 and response.json()["outcome"] == "matched"
        assert (pipe.commands[0].tenant_id, pipe.commands[0].key_id) == ("tenant-a", "fdk_abc")

    def test_non_match_is_still_200(self):
        """
        @tc TC-API02-001-J03
        @story US-API02-001
        """
        c, _ = client({**VERIFY, "matched": False, "similarity": 0.1})
        response = post(c)
        assert response.status_code == 200 and response.json()["outcome"] == "not_matched"

    def test_tenant_in_body_is_refused_and_nothing_runs(self):
        """
        @tc TC-API02-001-S01
        @story US-API02-001
        """
        c, pipe = client()
        assert post(c, {**BODY, "tenant_id": "other"}).status_code == 400 and pipe.commands == []

    def test_bad_key_401_and_missing_pieces_503(self):
        """
        @tc -
        @story US-API02-001
        """
        c, pipe = client()
        assert post(c, key="bad").status_code == 401 and pipe.commands == []
        assert post(client(guard=False)[0]).status_code == 503
        assert post(client(pipeline=False)[0]).status_code == 503
