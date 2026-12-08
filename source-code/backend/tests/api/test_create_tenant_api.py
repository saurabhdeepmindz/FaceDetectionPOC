"""
@file     tests/api/test_create_tenant_api.py
@module   Tenant administration
@description
  Tests of POST /admin/v1/tenants.
  In plain words: the closing cases of the create story.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-12
"""

from libs.common import RoleCode
from tests.api.tenant_app_kit import GOOD, SUPER, TenantKit

SUPPORT = {"X-Test-Role": str(int(RoleCode.PLATFORM_SUPPORT))}
VIEWER = {"X-Test-Role": str(int(RoleCode.VIEWER))}


class TestCreateTenantApi:
    """
    @class TestCreateTenantApi
    @story US-PLT01-002
    @subtask ST-PLT01-002-BE-12
    In plain words: the closing cases of the story, through the real route and services with in-memory stores.
    """

    def test_create_ok(self):
        """@tc TC-PLT01-002-P01"""
        k = TenantKit()
        r = k.post()
        body = r.json()
        assert r.status_code == 201 and body["status"] == "active" and body["short_code"] == "ALPHA" and body["invitation_sent"] is True
        assert body["limits"] == {"requests_per_minute": 60, "monthly_allowance": 300000}
        assert body["first_admin"] == {"name": "Asha Rao", "email": "a***@example.com"}
        assert len(k.committed("tenant")) == len(k.committed("limits")) == len(k.committed("admin")) == 1
        assert k.mails == [("asha@example.com", "raw-1")] and "raw-1" not in r.text and len(k.audits) == 1

    def test_validation_names_every_field(self):
        """@tc TC-PLT01-002-P02"""
        k = TenantKit()
        r = k.post({**GOOD, "name": "", "short_code": "no good!", "requests_per_minute": 0, "admin_email": "nope"})
        assert r.status_code == 400
        for field in ("name", "short_code", "requests_per_minute", "admin_email"):
            assert field in r.text
        assert k.committed("tenant") == [] and k.mails == []

    def test_duplicate_short_code_409(self):
        """@tc TC-PLT01-002-P03"""
        k = TenantKit()
        k.post()
        r = k.post({**GOOD, "name": "Beta Ltd", "short_code": "alpha"}, key="key-00000002")
        assert r.status_code == 409 and r.json()["error"]["code"] == "SHORT_CODE_IN_USE" and "Alpha Industries" in r.text
        assert len(k.committed("tenant")) == 1

    def test_double_send_one_tenant(self):
        """@tc TC-PLT01-002-P04"""
        k = TenantKit()
        first, second = k.post(), k.post()
        assert first.status_code == second.status_code == 201 and first.json() == second.json()
        assert len(k.committed("tenant")) == 1 and len(k.mails) == 1

    def test_the_same_key_with_another_body_is_409(self):
        """@tc TC-PLT01-002-P04"""
        k = TenantKit()
        k.post()
        assert k.post({**GOOD, "name": "Changed"}).status_code == 409 and len(k.committed("tenant")) == 1

    def test_a_missing_key_is_refused(self):
        """@tc TC-PLT01-002-P04"""
        k = TenantKit()
        r = k.app and __import__("asyncio").run(k._call("POST", "/admin/v1/tenants", json=GOOD, headers=SUPER))
        assert r.status_code == 400 and "Idempotency-Key" in r.text and k.committed("tenant") == []

    def test_two_same_code_race(self):
        """@tc TC-PLT01-002-P05"""
        k = TenantKit()
        codes = sorted(r.status_code for r in k.parallel([(GOOD, "key-00000001"), ({**GOOD, "name": "Other"}, "key-00000002")]))
        assert codes == [201, 409] and len(k.committed("tenant")) == 1

    def test_the_unique_index_race_gives_the_same_refusal(self):
        """@tc TC-PLT01-002-P05"""
        k = TenantKit(race=True)
        r = k.post()
        assert r.status_code == 409 and r.json()["error"]["code"] == "SHORT_CODE_IN_USE" and k.committed("tenant") == []

    def test_rollback_when_first_admin_fails(self):
        """@tc TC-PLT01-002-P01"""
        k = TenantKit(fail_admin=True)
        r = k.post()
        assert r.status_code == 500 and "hunter2" not in r.text
        assert (k.committed("tenant"), k.committed("limits"), k.committed("admin"), k.mails, k.audits) == ([], [], [], [], [])
        assert k.factory.rollbacks == 1

    def test_a_failed_mail_still_gives_201_with_invitation_sent_false(self):
        """@tc TC-PLT01-002-J03"""
        k = TenantKit(mail_ok=False)
        r = k.post()
        assert r.status_code == 201 and r.json()["invitation_sent"] is False and len(k.committed("tenant")) == 1

    def test_view_only_refused(self):
        """@tc TC-PLT01-002-P02"""
        for role in (SUPPORT, VIEWER):
            k = TenantKit()
            r = k.post(headers=role)
            assert r.status_code == 403 and k.committed("tenant") == []

    def test_no_session_is_401(self):
        """@tc TC-PLT01-002-S01"""
        k = TenantKit()
        r = __import__("asyncio").run(k._call("POST", "/admin/v1/tenants", json=GOOD, headers={"Idempotency-Key": "key-00000001"}))
        assert r.status_code == 401 and k.committed("tenant") == []

    def test_a_refusal_comes_before_the_body_is_read(self):
        """@tc TC-PLT01-002-S01"""
        k = TenantKit()
        assert k.post({"junk": 1}, headers=VIEWER).status_code == 403

    def test_hostile_text_is_plain(self):
        """@tc TC-PLT01-002-P03"""
        k = TenantKit()
        r = k.post({**GOOD, "name": "<script>alert(1)</script> & Co"})
        assert r.status_code == 201 and r.headers["content-type"].startswith("application/json")
        assert r.json()["name"] == "<script>alert(1)</script> & Co"
