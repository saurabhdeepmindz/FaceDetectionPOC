"""
@file     tests/security/test_check_route_guards.py
@module   Device API: recognition
@description
  Security tests of verify and identify: the key, its scope and the tenant from the key.
  In plain words: no key or a wrong key is one 401; a key without the scope is 403; a body cannot name another tenant, and another tenant's faces are never found.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API02-009
@subtask  ST-API02-009-BE-01
@owasp    A01 AC-SEC-API-02-01
"""

from apps.recognition_api.dependencies.api_key_dependency import ApiKeyDependency
from tests.api import test_enroll_guard_wiring as chain
from tests.api.test_enroll_guard_wiring import ENROLL_KEY
from tests.security.helpers.enroll_app_kit import body, build, photo

CHECK_BODY = {"group_id": "site-1", "external_user_id": "E-1", "frames": ["QUJD", "REVG"]}


def real_chain(limit: int = 20):
    """The enrol test's real key chain, with the same guard put in front of verify and identify (scope: recognize)."""
    client, *_ = chain.build(limit=limit)
    app = client.app
    inner = app.state.enroll_guard
    guard = ApiKeyDependency(inner._guard if hasattr(inner, "_guard") else inner, "recognize")
    app.state.verify_guard = app.state.identify_guard = guard
    return client


class TestCheckRouteGuards:
    """
    @class TestCheckRouteGuards
    @story US-API02-009
    @subtask ST-API02-009-BE-01
    In plain words: the guard of the two check routes.
    """

    def test_missing_or_wrong_key_is_one_401(self):
        """
        @tc TC-API02-009-S01
        @story US-API02-009
        """
        kit = build()
        replies = [kit.verify(key="nope"), kit.identify(key="nope"), kit.client.post("/v1/faces/verify", json={}), kit.client.post("/v1/faces/identify", json={})]
        assert {r.status_code for r in replies} == {401}
        assert len({r.json()["error"]["code"] for r in replies}) == 1

    def test_key_without_the_scope_is_403(self):
        """
        @tc TC-API02-009-S02
        @story US-API02-009
        """
        client = real_chain()
        for route in ("verify", "identify"):
            assert client.post(f"/v1/faces/{route}", json=CHECK_BODY, headers={"X-API-Key": ENROLL_KEY}).status_code == 403

    def test_wrong_keys_are_limited_on_the_check_routes_too(self):
        """
        @tc TC-API02-009-S04
        @story US-API02-009
        """
        client = real_chain(limit=2)
        codes = [client.post("/v1/faces/verify", json=CHECK_BODY, headers={"X-API-Key": "enrollkey.wrongsecret"}).status_code for _ in range(4)]
        assert codes[:2] == [401, 401] and codes[-1] == 429

    def test_tenant_comes_from_the_key_only(self):
        """
        @tc TC-API02-009-S03
        @story US-API02-009
        """
        kit = build()
        kit.enrol(payload=body("E-1", "face-1"))
        other = {"group_id": "site-1", "frames": [photo("face-1"), photo("face-1-2")]}
        assert kit.client.post("/v1/faces/identify", json={**other, "tenant_id": "tenant-a"}, headers={"X-API-Key": "key-b"}).status_code == 400
        assert kit.identify(key="key-b", face="face-1").json()["data"]["matched"] is False
        assert kit.verify(key="key-b", person="E-1", face="face-1").status_code != 200 or kit.verify(key="key-b", person="E-1", face="face-1").json()["data"]["matched"] is False
