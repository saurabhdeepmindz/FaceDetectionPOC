"""
@file     apps/admin_api/dependencies/test_idempotency_dependency.py
@module   Input handling
@description
  Unit tests of the admin idempotency guard.
  In plain words: a changing request needs a good key; the service gets a hash of method, path and body, never the body.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/admin_api/dependencies/test_idempotency_dependency.py
@lld-synced v0.1
@status   built
@story    US-SEC01-010
@subtask  ST-SEC01-010-BE-05
"""
import asyncio

import pytest
from starlette.datastructures import URL, Headers

from apps.admin_api.dependencies.idempotency_dependency import IdempotencyDependency
from libs.common import ConflictException, InvalidRequestException

KEY = "a1b2c3d4-e5f6"


class FakeRequest:
    def __init__(self, method="POST", path="/tenants", body=b"{}", headers=None):
        self.method, self.url, self._body = method, URL(f"https://x.example{path}"), body
        self.headers = Headers(headers or {})

    async def body(self):
        return self._body


class FakeService:
    """Stand-in for IdempotencyService: remembers the calls; may answer or refuse."""

    def __init__(self, answer="record", error=None, awaitable=True):
        self.calls, self.answer, self.error, self.awaitable = [], answer, error, awaitable

    def begin(self, scope, key, request_hash):
        self.calls.append((scope, key, request_hash))
        if self.error:
            raise self.error
        if not self.awaitable:
            return self.answer

        async def done():
            return self.answer

        return done()


def call(dep, request, scope="scope"):
    return asyncio.run(dep(request, scope))


class TestIdempotencyDependency:
    """
    @class TestIdempotencyDependency
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-05
    In plain words: the tests of this piece (supporting, no TC id).
    """

    def test_a_request_that_changes_nothing_passes_without_a_key(self):
        """
        @tc -
        @story US-SEC01-010
        """
        service = FakeService()
        for method in ("GET", "HEAD", "OPTIONS"):
            assert call(IdempotencyDependency(service), FakeRequest(method=method)) is None
        assert service.calls == []

    def test_the_service_gets_scope_key_and_a_hash(self):
        """
        @tc -
        @story US-SEC01-010
        """
        service = FakeService(answer="first-result")
        out = call(IdempotencyDependency(service), FakeRequest(headers={"Idempotency-Key": KEY}), scope="S")
        assert out == "first-result"
        scope, key, request_hash = service.calls[0]
        assert (scope, key) == ("S", KEY) and len(request_hash) == 64

    def test_a_synchronous_service_also_works(self):
        """
        @tc -
        @story US-SEC01-010
        """
        service = FakeService(answer="r", awaitable=False)
        assert call(IdempotencyDependency(service), FakeRequest(headers={"Idempotency-Key": KEY})) == "r"

    def test_hash_changes_with_body_path_and_method_and_is_stable(self):
        """
        @tc -
        @story US-SEC01-010
        In plain words: another body with the same key is seen as different (the service then answers a conflict).
        """
        hashes = []
        for req in (
            FakeRequest(body=b"{}"),
            FakeRequest(body=b"{}"),
            FakeRequest(body=b'{"a":1}'),
            FakeRequest(body=b"{}", path="/other"),
            FakeRequest(method="PUT", body=b"{}"),
        ):
            service = FakeService()
            req.headers = Headers({"Idempotency-Key": KEY})
            call(IdempotencyDependency(service), req)
            hashes.append(service.calls[0][2])
        assert hashes[0] == hashes[1]
        assert len(set(hashes)) == 4

    def test_part_boundaries_cannot_be_forged(self):
        """
        @tc -
        @story US-SEC01-010
        In plain words: moving a byte from the path to the body gives another hash.
        """
        a, b = FakeService(), FakeService()
        call(IdempotencyDependency(a), FakeRequest(path="/ab", body=b"c", headers={"Idempotency-Key": KEY}))
        call(IdempotencyDependency(b), FakeRequest(path="/a", body=b"bc", headers={"Idempotency-Key": KEY}))
        assert a.calls[0][2] != b.calls[0][2]

    def test_missing_key_on_a_changing_request_is_refused(self):
        """
        @tc -
        @story US-SEC01-010
        """
        service = FakeService()
        with pytest.raises(InvalidRequestException) as caught:
            call(IdempotencyDependency(service), FakeRequest())
        assert caught.value.issues == [{"field": "Idempotency-Key", "rule": "required"}]
        assert service.calls == []

    def test_missing_key_passes_when_the_route_does_not_require_one(self):
        """
        @tc -
        @story US-SEC01-010
        """
        assert call(IdempotencyDependency(FakeService(), required=False), FakeRequest()) is None

    @pytest.mark.parametrize("bad", ["short", "has space in it", "line\nbreak-1234", "x" * 256, "semi;colon-1234", "ünïcode-key-1"])
    def test_a_bad_key_is_refused_and_not_echoed(self, bad):
        """
        @tc -
        @story US-SEC01-010
        """
        service = FakeService()
        request = FakeRequest()
        request.headers = Headers(raw=[(b"idempotency-key", bad.encode("utf-8"))])
        with pytest.raises(InvalidRequestException) as caught:
            call(IdempotencyDependency(service), request)
        assert caught.value.issues == [{"field": "Idempotency-Key", "rule": "format"}]
        assert bad not in str(caught.value) and service.calls == []

    def test_a_conflict_of_the_service_goes_up_unchanged(self):
        """
        @tc -
        @story US-SEC01-010
        In plain words: a key with another body, or one still running, reaches the caller as CONFLICT.
        """
        with pytest.raises(ConflictException):
            call(IdempotencyDependency(FakeService(error=ConflictException())), FakeRequest(headers={"Idempotency-Key": KEY}))
