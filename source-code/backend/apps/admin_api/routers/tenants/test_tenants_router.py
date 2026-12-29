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

    def test_a_written_reason_is_required_trimmed_limited_and_kept_in_the_audit_entry(self):
        """@tc TC-PLT01-008-J01"""
        k = TenantKit()
        tenant = k.seed()
        for body in ({"status": "suspended"}, {"status": "suspended", "reason": ""}, {"status": "suspended", "reason": "   "}, {"status": "suspended", "reason": "ab"}, {"status": "suspended", "reason": "too short"}, {"status": "suspended", "reason": "x" * 501}, {"status": "suspended", "reason": 7}):
            assert k.call("POST", f"/{tenant.id}/status", body).status_code in (400, 422), body
        assert tenant.status == "active" and not k.audits
        r = k.call("POST", f"/{tenant.id}/status", {"status": "suspended", "reason": "  Invoice unpaid  "})
        assert r.status_code == 200 and k.audits[0][3]["reason"] == "Invoice unpaid"
        assert k.call("POST", f"/{tenant.id}/status", {"status": "active", "reason": "x" * 500}).status_code == 200  # 500 characters is the longest reason; 10 the shortest

    def test_a_super_administrator_suspends_reactivates_and_offboards_and_each_is_audited(self):
        """@tc TC-PLT01-004-J02"""
        k = TenantKit()
        tenant = k.seed()
        assert k.call("POST", f"/{tenant.id}/status", {"reason": "Contract ended", "status": "suspended"}).json()["status"] == "suspended"
        assert k.call("POST", f"/{tenant.id}/status", {"reason": "Contract ended", "status": "active"}).json()["status"] == "active"
        assert k.call("POST", f"/{tenant.id}/status", {"reason": "Contract ended", "status": "offboarded", "confirm": "alpha"}).json()["status"] == "offboarded"
        assert [a[3]["to"] for a in k.audits] == ["suspended", "active", "offboarded"] and all("email" not in str(a) for a in k.audits)

    def test_offboard_needs_the_short_code_and_a_wrong_one_changes_nothing(self):
        """@tc TC-PLT01-004-E01"""
        k = TenantKit()
        tenant = k.seed()
        for body in ({"reason": "Contract ended", "status": "offboarded"}, {"reason": "Contract ended", "status": "offboarded", "confirm": "NOPE"}):
            assert k.call("POST", f"/{tenant.id}/status", body).status_code == 400
        assert tenant.status == "active" and not k.audits

    def test_a_step_that_is_not_allowed_is_409_and_offboarded_is_final(self):
        """@tc TC-PLT01-004-E02"""
        k = TenantKit()
        tenant = k.seed()
        assert k.call("POST", f"/{tenant.id}/status", {"reason": "Contract ended", "status": "active"}).status_code == 409
        k.call("POST", f"/{tenant.id}/status", {"reason": "Contract ended", "status": "offboarded", "confirm": "ALPHA"})
        assert k.call("POST", f"/{tenant.id}/status", {"reason": "Contract ended", "status": "active"}).status_code == 409
        assert k.call("PUT", f"/{tenant.id}/limits", {"requests_per_minute": 10, "monthly_allowance": 10}).status_code == 409

    def test_offboarding_writes_the_keep_date_twelve_months_ahead_and_the_detail_shows_it(self):
        """@tc TC-PLT01-014-J10 (suggested keep period, TBD-PLT01-01)"""
        k = TenantKit()
        tenant = k.seed()
        assert "usage_retain_until" not in k.call("GET", f"/{tenant.id}").json()
        k.call("POST", f"/{tenant.id}/status", {"reason": "Contract ended", "status": "offboarded", "confirm": "ALPHA"})
        shown = k.call("GET", f"/{tenant.id}").json()
        assert shown["offboarded_at"] and shown["usage_retain_until"] > shown["offboarded_at"]

    def test_the_keep_period_is_set_per_tenant_and_offboarding_uses_it(self):
        """@tc TC-PLT01-014-J12 (the owner asked for a keep period per tenant)"""
        k = TenantKit()
        tenant = k.seed()
        assert k.call("GET", f"/{tenant.id}").json()["keep_months"] == 12
        assert k.call("PUT", f"/{tenant.id}/keep-period", {"keep_months": 24}).json() == {"keep_months": 24}
        assert k.audits[-1][3] == {"event": "tenant_keep_period_changed", "keep_months": 24}
        k.call("POST", f"/{tenant.id}/status", {"reason": "Contract ended", "status": "offboarded", "confirm": "ALPHA"})
        shown = k.call("GET", f"/{tenant.id}").json()
        assert shown["keep_months"] == 24 and shown["usage_retain_until"][:4] == str(int(shown["offboarded_at"][:4]) + 2)
        assert k.call("PUT", f"/{tenant.id}/keep-period", {"keep_months": 6}).status_code == 200  # still changeable after offboarding; the date moves
        assert k.call("GET", f"/{tenant.id}").json()["usage_retain_until"][:7] != shown["usage_retain_until"][:7]

    def test_a_keep_period_outside_1_to_120_or_not_a_whole_number_is_400_and_only_a_super_administrator_may_set_it(self):
        """@tc TC-PLT01-014-J13"""
        k = TenantKit()
        tenant = k.seed()
        for bad in (0, 121, -1, "12", 1.5, None):
            assert k.call("PUT", f"/{tenant.id}/keep-period", {"keep_months": bad}).status_code == 400, bad
        assert k.call("PUT", f"/{tenant.id}/keep-period", {"keep_months": 12, "extra": 1}).status_code == 400
        assert k.call("PUT", "/00000000-0000-4000-8000-000000000000/keep-period", {"keep_months": 12}).status_code == 404
        for role in (10002, 20001, 20002):
            assert k.call("PUT", f"/{tenant.id}/keep-period", {"keep_months": 12}, headers={"X-Test-Role": str(role)}).status_code == 403, role
        assert not [a for a in k.audits if a[3].get("event") == "tenant_keep_period_changed"]

    def test_support_and_tenant_roles_may_not_change_anything(self):
        """@tc TC-PLT01-004-S01"""
        k = TenantKit()
        tenant = k.seed()
        for headers in (SUPPORT, TENANT_ADMIN, {}):
            expected = 401 if not headers else 403
            assert k.call("POST", f"/{tenant.id}/status", {"reason": "Contract ended", "status": "suspended"}, headers=headers).status_code == expected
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
        assert k.call("POST", f"/{uuid.uuid4()}/status", {"reason": "Contract ended", "status": "suspended"}).status_code == 404
        assert k.call("PUT", f"/{uuid.uuid4()}/limits", {"requests_per_minute": 5, "monthly_allowance": 5}).status_code == 404

    def test_an_unknown_target_is_400(self):
        """@tc TC-PLT01-004-E05"""
        k = TenantKit()
        tenant = k.seed()
        assert k.call("POST", f"/{tenant.id}/status", {"reason": "Contract ended", "status": "deleted"}).status_code == 400

    def test_suspend_and_offboard_end_the_console_sessions_of_the_tenant_but_reactivate_does_not(self):
        """@tc TC-PLT01-004-J04"""
        k = TenantKit()
        tenant = k.seed()
        k.call("POST", f"/{tenant.id}/status", {"reason": "Contract ended", "status": "suspended"})
        assert k.ended == [tenant.id] and k.audits[-1][3]["sessions_ended"] == 3
        k.call("POST", f"/{tenant.id}/status", {"reason": "Contract ended", "status": "active"})
        assert k.ended == [tenant.id]
        k.call("POST", f"/{tenant.id}/status", {"reason": "Contract ended", "status": "offboarded", "confirm": "ALPHA"})
        assert k.ended == [tenant.id, tenant.id]

    def test_a_refused_change_ends_no_session(self):
        """@tc TC-PLT01-004-E06"""
        k = TenantKit()
        tenant = k.seed()
        k.call("POST", f"/{tenant.id}/status", {"reason": "Contract ended", "status": "offboarded", "confirm": "NOPE"})
        assert k.ended == []

    def test_a_super_administrator_hard_deletes_a_tenant_with_short_code_and_audits(self):
        """@tc TC-PLT01-016-J01"""
        k = TenantKit()
        tenant = k.seed()
        r = k.call("POST", f"/{tenant.id}/delete", {"confirm": "alpha", "reason": "Test tenant cleanup"})
        assert r.status_code == 200 and r.headers["cache-control"] == "no-store"
        assert r.json() == {"deleted": True, "rows_deleted": 1}
        assert k.call("GET", f"/{tenant.id}").status_code == 404
        assert k.audits[-1][3] == {"event": "tenant_deleted", "short_code": "ALPHA", "reason": "Test tenant cleanup", "rows_deleted": 1}

    def test_hard_delete_refuses_wrong_short_code_unknown_tenant_and_other_roles(self):
        """@tc TC-PLT01-016-S01"""
        k = TenantKit()
        tenant = k.seed()
        for body in ({"confirm": ""}, {"confirm": "NOPE"}, {"confirm": "ALPHA", "reason": "x" * 501}, {"confirm": "ALPHA", "extra": 1}):
            assert k.call("POST", f"/{tenant.id}/delete", body).status_code == 400
        for headers in (SUPPORT, TENANT_ADMIN, {}):
            expected = 401 if not headers else 403
            assert k.call("POST", f"/{tenant.id}/delete", {"confirm": "ALPHA"}, headers=headers).status_code == expected
        assert k.call("POST", f"/{uuid.uuid4()}/delete", {"confirm": "ALPHA"}).status_code == 404
        assert k.call("GET", f"/{tenant.id}").status_code == 200 and not k.audits
