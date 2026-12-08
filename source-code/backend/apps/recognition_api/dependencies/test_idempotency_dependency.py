"""
@file     apps/recognition_api/dependencies/test_idempotency_dependency.py
@module   Input handling
@description
  Supporting tests of IdempotencyDependency: header, body hash, first run, repeat, conflict.
  In plain words: a repeated create request with the same key and body gets the first answer and runs nothing twice.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/dependencies/test_idempotency_dependency.py
@lld-synced v0.1
@status   built
@story    US-SEC01-010
@subtask  ST-SEC01-010-BE-04
"""
import hashlib
from typing import Annotated

from fastapi import Depends, FastAPI, Request
from starlette.responses import JSONResponse
from starlette.testclient import TestClient

from apps.recognition_api.dependencies.idempotency_dependency import HEADER, IdempotencyDependency
from libs.common import BaseApiException, FakeClock, TenantScope
from libs.database.repositories.idempotency_key.idempotency_key_fakes import InMemoryIdempotencyRepository
from libs.database.services.idempotency_service import IdempotencyOutcome, IdempotencyService

TENANT = "11111111-1111-4111-8111-111111111111"
OTHER = "22222222-2222-4222-8222-222222222222"
KEY = "key-0123456789"


def _build(required=True):
    ran, clock = [], FakeClock()
    service = IdempotencyService(InMemoryIdempotencyRepository(), clock)
    dependency = IdempotencyDependency(service, required=required)
    scope = {"value": TenantScope.for_tenant(TENANT, "key-1")}
    app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)

    async def get_outcome(request: Request) -> IdempotencyOutcome | None:
        return await dependency(request, scope["value"])

    async def run(request: Request, outcome: Annotated[IdempotencyOutcome | None, Depends(get_outcome)]):
        if outcome is not None and not outcome.first:
            return JSONResponse(outcome.response, headers={"Idempotent-Replay": "true"})
        ran.append(await request.body())
        result = {"id": len(ran)}
        if outcome is not None:
            await service.complete(outcome.record, result)
        return result

    app.add_api_route("/v1/faces/enroll", run, methods=["POST"])
    app.add_api_route("/v1/faces/other", run, methods=["POST"])

    @app.exception_handler(BaseApiException)
    async def refuse(_request: Request, exc: BaseApiException):
        return JSONResponse({"error": {"code": exc.code}}, status_code=exc.http_status)

    return TestClient(app, raise_server_exceptions=False), ran, scope, service


class TestIdempotencyDependency:
    """
    @class TestIdempotencyDependency
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-04
    @owasp A04 AC-SEC-PLT-20
    In plain words: the tests of this piece (supporting, no TC id; the security cases are in tests/security/test_idempotency.py).
    """

    def test_the_first_call_runs_and_a_repeat_returns_the_first_answer(self):
        """
        @tc -
        @story US-SEC01-010
        """
        client, ran, _, _ = _build()
        first = client.post("/v1/faces/enroll", content=b'{"a":1}', headers={HEADER: KEY})
        again = client.post("/v1/faces/enroll", content=b'{"a":1}', headers={HEADER: KEY})
        assert first.json() == again.json() == {"id": 1} and len(ran) == 1
        assert again.headers["Idempotent-Replay"] == "true"

    def test_the_same_key_with_another_body_is_a_conflict(self):
        """
        @tc -
        @story US-SEC01-010
        """
        client, ran, _, _ = _build()
        client.post("/v1/faces/enroll", content=b'{"a":1}', headers={HEADER: KEY})
        clash = client.post("/v1/faces/enroll", content=b'{"a":2}', headers={HEADER: KEY})
        assert clash.status_code == 409 and clash.json()["error"]["code"] == "CONFLICT" and len(ran) == 1

    def test_the_same_key_on_another_route_is_a_conflict_not_a_replay(self):
        """
        @tc -
        @story US-SEC01-010
        In plain words: the route is part of what is hashed, so a key cannot be used to read the answer of another action.
        """
        client, ran, _, _ = _build()
        client.post("/v1/faces/enroll", content=b"{}", headers={HEADER: KEY})
        other = client.post("/v1/faces/other", content=b"{}", headers={HEADER: KEY})
        assert other.status_code == 409 and len(ran) == 1

    def test_another_tenant_with_the_same_key_runs_on_its_own(self):
        """
        @tc -
        @story US-SEC01-010
        """
        client, ran, scope, _ = _build()
        client.post("/v1/faces/enroll", content=b"{}", headers={HEADER: KEY})
        scope["value"] = TenantScope.for_tenant(OTHER, "key-2")
        assert client.post("/v1/faces/enroll", content=b"{}", headers={HEADER: KEY}).json() == {"id": 2} and len(ran) == 2

    def test_a_missing_header_is_refused_when_required_and_passes_when_not(self):
        """
        @tc -
        @story US-SEC01-010
        """
        client, ran, _, _ = _build(required=True)
        response = client.post("/v1/faces/enroll", content=b"{}")
        assert response.status_code == 400 and not ran
        client, ran, _, _ = _build(required=False)
        assert client.post("/v1/faces/enroll", content=b"{}").status_code == 200 and len(ran) == 1

    def test_a_badly_formed_key_is_refused_and_nothing_runs(self):
        """
        @tc -
        @story US-SEC01-010
        """
        client, ran, _, _ = _build()
        for bad in ("short", "x" * 300, "has space in it", "semi;colon-key", "new\x7fline-key"):
            assert client.post("/v1/faces/enroll", content=b"{}", headers={HEADER: bad}).status_code == 400, bad
        assert not ran

    def test_the_hash_covers_method_route_and_body(self):
        """
        @tc -
        @story US-SEC01-010
        """
        assert IdempotencyDependency.request_hash("POST", "/v1/faces/enroll", b"x") == hashlib.sha256(b"POST /v1/faces/enroll\nx").hexdigest()
        assert IdempotencyDependency.request_hash("POST", "/a", b"x") != IdempotencyDependency.request_hash("POST", "/b", b"x")

    def test_a_failed_first_run_frees_the_key_for_a_retry(self):
        """
        @tc -
        @story US-SEC01-010
        """
        client, ran, _, service = _build()
        outcome_holder = {}

        async def begin():
            req_hash = IdempotencyDependency.request_hash("POST", "/v1/faces/enroll", b"{}")
            outcome_holder["o"] = await service.begin(TenantScope.for_tenant(TENANT, "key-1"), KEY, req_hash)
            await service.fail(outcome_holder["o"].record)

        import asyncio

        asyncio.run(begin())
        assert client.post("/v1/faces/enroll", content=b"{}", headers={HEADER: KEY}).json() == {"id": 1} and len(ran) == 1
