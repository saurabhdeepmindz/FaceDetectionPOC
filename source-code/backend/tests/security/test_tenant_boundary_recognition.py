"""
@file     tests/security/test_tenant_boundary_recognition.py
@module   Error handling
@description
  TestTenantBoundaryRecognition two tenants, identical embedding, RLS check, ID probing.
  In plain words: TestTenantBoundaryRecognition two tenants, identical embedding, RLS check, ID probing. Key, scope, tenant and reply tests of verify and identify (S06, the row-level check, runs on PostgreSQL in tests/postgres).
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/tests/security/test_tenant_boundary_recognition.py
@lld-synced v0.1
@status   built
@story    US-API02-016
@subtask  ST-API02-016-IN-01
@contract C-API02-01, C-API02-02
"""

from tests.api.test_enroll_guard_wiring import ENROLL_KEY, RECOGNIZE_KEY, REVOKED_KEY
from tests.security.helpers.enroll_app_kit import body, build, photo
from tests.security.test_check_route_guards import CHECK_BODY, real_chain

ROUTES = ("verify", "identify")


def two_tenants():
    kit = build()
    kit.enrol(key="key-a", payload=body("E-A", "face-shared"))
    kit.enrol(key="key-b", payload={**body("E-B-ONLY", "face-shared"), "group_id": "site-1"})
    return kit


class TestTenantBoundaryRecognition:
    """
    @class TestTenantBoundaryRecognition
    @story US-API02-016
    @subtask ST-API02-016-IN-01
    @owasp A01 AC-SEC-API-02-01
    In plain words: two tenants, an identical face, and a caller who tries every way to see the other side.
    """

    def test_tc_api02_016_s01(self):
        """
        @tc TC-API02-016-S01
        @story US-API02-016
        @owasp A01 AC-SEC-API-02-01
        """
        client = real_chain()
        for route in ROUTES:
            for headers in ({}, {"X-API-Key": "unknown1." + "x" * 24}, {"X-API-Key": REVOKED_KEY}, {"Cookie": "session=console-cookie"}):
                reply = client.post(f"/v1/faces/{route}", json=CHECK_BODY, headers=headers)
                assert reply.status_code == 401, (route, headers)

    def test_tc_api02_016_s02(self):
        """
        @tc TC-API02-016-S02
        @story US-API02-016
        @owasp A01 AC-SEC-API-02-02
        """
        client = real_chain()
        for route in ROUTES:
            assert client.post(f"/v1/faces/{route}", json=CHECK_BODY, headers={"X-API-Key": ENROLL_KEY}).status_code == 403
        assert RECOGNIZE_KEY != ENROLL_KEY

    def test_tc_api02_016_s03(self):
        """
        @tc TC-API02-016-S03
        @story US-API02-016
        @owasp A01 AC-SEC-API-02-03
        """
        kit = two_tenants()
        found = kit.identify(key="key-a", face="face-shared").json()["data"]
        assert found["best_match"]["external_user_id"] == "E-A" and "E-B-ONLY" not in str(found)
        for route_body in ({"tenant_id": "tenant-b"}, {"group_id": "tenant-b/site-1"}):
            reply = kit.client.post("/v1/faces/identify", json={"group_id": "site-1", "frames": [photo("face-shared"), photo("face-shared-2")], **route_body},
                                    headers={"X-API-Key": "key-a"})
            assert "E-B-ONLY" not in reply.text

    def test_tc_api02_016_s04(self):
        """
        @tc TC-API02-016-S04
        @story US-API02-016
        @owasp A01 AC-SEC-API-02-15
        """
        kit = two_tenants()
        for reply in (kit.identify(key="key-a", face="face-shared"), kit.verify(key="key-a", person="E-A", face="face-shared")):
            text, data = reply.text.lower(), reply.json()["data"]
            for leak in ("embedding", "template", "vector", "e-b-only"):
                assert leak not in text
            similarity = data.get("similarity", data.get("best_similarity"))
            assert 0.0 <= similarity <= 1.0

    def test_tc_api02_016_s05(self):
        """
        @tc TC-API02-016-S05
        @story US-API02-016
        @owasp A01 AC-SEC-API-02-16
        """
        kit = two_tenants()
        in_other = kit.verify(key="key-a", person="E-B-ONLY", face="face-shared")
        nowhere = kit.verify(key="key-a", person="E-NOWHERE", face="face-shared")
        assert in_other.status_code == nowhere.status_code
        strip = lambda r: {k: v for k, v in r.json().items() if k not in ("request_id", "data")} | {"err": r.json().get("error", {}).get("message")}
        assert strip(in_other) == strip(nowhere)
