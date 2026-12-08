"""
@file     apps/admin_api/routers/tenants/test_tenants_router.py
@module   Tenant administration
@description
  Tests of the tenant routes (guard and path).
  In plain words: who may call, and what a bad path does.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-003
@subtask  ST-PLT01-003-BE-02
"""
import uuid

from libs.common import RoleCode
from tests.api.tenant_app_kit import SUPER, TenantKit

SUPPORT = {"X-Test-Role": str(int(RoleCode.PLATFORM_SUPPORT))}
VIEWER = {"X-Test-Role": str(int(RoleCode.VIEWER))}
TENANT_ADMIN = {"X-Test-Role": str(int(RoleCode.TENANT_ADMIN))}
SOME = "11111111-1111-4111-8111-111111111111"


class TestTenantsRouter:
    def test_resend_is_for_the_super_administrator_only(self):
        """@tc TC-PLT01-003-J01"""
        k = TenantKit()
        k.post()
        tenant_id = k.committed("tenant")[0].id
        for role in (SUPPORT, VIEWER, TENANT_ADMIN):
            assert k.resend(tenant_id, headers=role).status_code == 403
        assert len(k.mails) == 1

    def test_resend_without_a_session_is_401(self):
        """@tc TC-PLT01-003-P01"""
        assert TenantKit().resend(SOME, headers={}).status_code == 401

    def test_a_path_that_is_not_an_identifier_is_refused(self):
        """@tc TC-PLT01-003-P01"""
        k = TenantKit()
        assert k.resend("not-an-id").status_code == 400 and k.resend("1; drop table").status_code in (400, 404)

    def test_create_is_for_the_super_administrator_only(self):
        """@tc TC-PLT01-002-S01"""
        for role in (SUPPORT, VIEWER, TENANT_ADMIN):
            k = TenantKit()
            assert k.post(headers=role).status_code == 403 and k.committed("tenant") == []
        assert TenantKit().post(headers=SUPER).status_code == 201


class TestListRoute:
    def test_both_platform_roles_read_and_the_others_are_refused(self):
        """@tc TC-PLT01-001-S01"""
        k = TenantKit()
        k.post()
        assert k.listing(headers=SUPER).status_code == 200 and k.listing(headers=SUPPORT).status_code == 200
        assert k.listing(headers=VIEWER).status_code == 403 and k.listing(headers=TENANT_ADMIN).status_code == 403 and k.listing(headers={}).status_code == 401

    def test_the_answer_has_the_listed_fields_the_page_and_the_total_and_is_not_cached(self):
        """@tc TC-PLT01-001-J01"""
        k = TenantKit()
        k.post()
        r = k.listing()
        body = r.json()
        assert r.headers["cache-control"] == "no-store" and (body["offset"], body["limit"], body["total"]) == (0, 25, 1)
        assert set(body["items"][0]) <= {"id", "display_no", "name", "short_code", "status", "delivery_type", "region", "primary_contact", "created_at"} and body["items"][0]["short_code"] == "ALPHA"
        assert "admin" not in str(body).lower() and "asha" not in str(body).lower()

    def test_q_status_offset_and_limit_reach_the_read_and_the_limit_is_capped(self):
        """@tc TC-PLT01-001-J02"""
        k = TenantKit()
        k.listing("?q=alp&status=active&offset=20&limit=10")
        k.listing("?limit=100000")
        assert k.listed[0] == ("alp", "active", 20, 10) and k.listed[1][3] <= 200

    def test_a_bad_filter_is_400_and_nothing_is_read(self):
        """@tc TC-PLT01-001-E01"""
        k = TenantKit()
        for query in ("?status=gone", "?offset=-1", "?offset=abc", "?limit=0", "?limit=-3", "?q=" + "a" * 101):
            assert k.listing(query).status_code in (400, 422), query
        assert k.listed == []


SUPPORT = {"X-Test-Role": str(int(RoleCode.PLATFORM_SUPPORT))}
TENANT_ADMIN = {"X-Test-Role": str(int(RoleCode.TENANT_ADMIN))}


class TestLifecycleRoutes:
    def test_detail_shows_the_tenant_with_its_limits_to_both_platform_roles(self):
        """@tc TC-PLT01-004-J01"""
        k = TenantKit()
        tenant = k.seed()
        for headers in (SUPER, SUPPORT):
            r = k.call("GET", f"/{tenant.id}", headers=headers)
            assert r.status_code == 200 and r.headers["cache-control"] == "no-store"
            assert r.json()["limits"] == {"requests_per_minute": 60, "monthly_allowance": 300000} and r.json()["status"] == "active"
        assert k.call("GET", f"/{tenant.id}", headers=TENANT_ADMIN).status_code == 403
        assert k.call("GET", f"/{uuid.uuid4()}").status_code == 404

    def test_a_super_administrator_suspends_reactivates_and_offboards_and_each_is_audited(self):
        """@tc TC-PLT01-004-J02"""
        k = TenantKit()
        tenant = k.seed()
        assert k.call("POST", f"/{tenant.id}/status", {"status": "suspended"}).json()["status"] == "suspended"
        assert k.call("POST", f"/{tenant.id}/status", {"status": "active"}).json()["status"] == "active"
        assert k.call("POST", f"/{tenant.id}/status", {"status": "offboarded", "confirm": "alpha"}).json()["status"] == "offboarded"
        assert [a[3]["to"] for a in k.audits] == ["suspended", "active", "offboarded"] and all("email" not in str(a) for a in k.audits)

    def test_offboard_needs_the_short_code_and_a_wrong_one_changes_nothing(self):
        """@tc TC-PLT01-004-E01"""
        k = TenantKit()
        tenant = k.seed()
        for body in ({"status": "offboarded"}, {"status": "offboarded", "confirm": "NOPE"}):
            assert k.call("POST", f"/{tenant.id}/status", body).status_code == 400
        assert tenant.status == "active" and not k.audits

    def test_a_step_that_is_not_allowed_is_409_and_offboarded_is_final(self):
        """@tc TC-PLT01-004-E02"""
        k = TenantKit()
        tenant = k.seed()
        assert k.call("POST", f"/{tenant.id}/status", {"status": "active"}).status_code == 409
        k.call("POST", f"/{tenant.id}/status", {"status": "offboarded", "confirm": "ALPHA"})
        assert k.call("POST", f"/{tenant.id}/status", {"status": "active"}).status_code == 409
        assert k.call("PUT", f"/{tenant.id}/limits", {"requests_per_minute": 10, "monthly_allowance": 10}).status_code == 409

    def test_support_and_tenant_roles_may_not_change_anything(self):
        """@tc TC-PLT01-004-S01"""
        k = TenantKit()
        tenant = k.seed()
        for headers in (SUPPORT, TENANT_ADMIN, {}):
            expected = 401 if not headers else 403
            assert k.call("POST", f"/{tenant.id}/status", {"status": "suspended"}, headers=headers).status_code == expected
            assert k.call("PUT", f"/{tenant.id}/limits", {"requests_per_minute": 10, "monthly_allowance": 10}, headers=headers).status_code == expected
        assert tenant.status == "active" and k.limit_rows[tenant.id].requests_per_minute == 60

    def test_the_limits_are_set_in_range_and_audited(self):
        """@tc TC-PLT01-004-J03"""
        k = TenantKit()
        tenant = k.seed()
        r = k.call("PUT", f"/{tenant.id}/limits", {"requests_per_minute": 120, "monthly_allowance": 500000})
        assert r.status_code == 200 and r.json() == {"requests_per_minute": 120, "monthly_allowance": 500000}
        assert k.limit_rows[tenant.id].monthly_allowance == 500000 and k.audits[-1][3]["event"] == "tenant_limits_changed"

    def test_limits_out_of_range_or_of_the_wrong_kind_are_400_and_nothing_is_written(self):
        """@tc TC-PLT01-004-E03"""
        k = TenantKit()
        tenant = k.seed()
        for body in ({"requests_per_minute": 0, "monthly_allowance": 5}, {"requests_per_minute": 6001, "monthly_allowance": 5}, {"requests_per_minute": 5, "monthly_allowance": 100_000_001},
                     {"requests_per_minute": "5", "monthly_allowance": 5}, {"requests_per_minute": True, "monthly_allowance": 5}, {"requests_per_minute": 5}, {"requests_per_minute": 5, "monthly_allowance": 5, "x": 1}):
            assert k.call("PUT", f"/{tenant.id}/limits", body).status_code == 400
        assert k.limit_rows[tenant.id].requests_per_minute == 60 and not k.audits

    def test_an_unknown_tenant_is_404_for_both_changes(self):
        """@tc TC-PLT01-004-E04"""
        k = TenantKit()
        assert k.call("POST", f"/{uuid.uuid4()}/status", {"status": "suspended"}).status_code == 404
        assert k.call("PUT", f"/{uuid.uuid4()}/limits", {"requests_per_minute": 5, "monthly_allowance": 5}).status_code == 404

    def test_an_unknown_target_is_400(self):
        """@tc TC-PLT01-004-E05"""
        k = TenantKit()
        tenant = k.seed()
        assert k.call("POST", f"/{tenant.id}/status", {"status": "deleted"}).status_code == 400

    def test_suspend_and_offboard_end_the_console_sessions_of_the_tenant_but_reactivate_does_not(self):
        """@tc TC-PLT01-004-J04"""
        k = TenantKit()
        tenant = k.seed()
        k.call("POST", f"/{tenant.id}/status", {"status": "suspended"})
        assert k.ended == [tenant.id] and k.audits[-1][3]["sessions_ended"] == 3
        k.call("POST", f"/{tenant.id}/status", {"status": "active"})
        assert k.ended == [tenant.id]
        k.call("POST", f"/{tenant.id}/status", {"status": "offboarded", "confirm": "ALPHA"})
        assert k.ended == [tenant.id, tenant.id]

    def test_a_refused_change_ends_no_session(self):
        """@tc TC-PLT01-004-E06"""
        k = TenantKit()
        tenant = k.seed()
        k.call("POST", f"/{tenant.id}/status", {"status": "offboarded", "confirm": "NOPE"})
        assert k.ended == []
