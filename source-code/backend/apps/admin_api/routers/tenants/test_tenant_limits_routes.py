"""
@file     apps/admin_api/routers/tenants/test_tenant_limits_routes.py
@module   Tenant limits
@description
  Tests of the capability switches and the allowance view of one tenant.
  In plain words: both platform roles read, only the Super Administrator changes; a bad name or value is 400 and writes nothing; every real change is audited with the old and new values.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-003, US-PLT02-004, US-PLT02-006, US-PLT02-007
@subtask  ST-PLT02-003-BE-03
"""
import uuid

from libs.common import RoleCode
from tests.api.tenant_app_kit import TenantKit

SUPPORT = {"X-Test-Role": str(int(RoleCode.PLATFORM_SUPPORT))}
TENANT_ADMIN = {"X-Test-Role": str(int(RoleCode.TENANT_ADMIN))}
OFF = {"infrared": False, "standalone_liveness": False}


class TestFeatureRoutes:
    def test_both_platform_roles_read_every_capability_and_a_new_tenant_has_them_all_off(self):
        """@tc TC-PLT02-007-J01"""
        k = TenantKit()
        t = k.seed()
        for headers in (None, SUPPORT):
            r = k.call("GET", f"/{t.id}/features", headers=headers)
            assert r.status_code == 200 and r.json() == {"features": OFF} and r.headers["cache-control"] == "no-store"
        assert k.call("GET", f"/{t.id}/features", headers=TENANT_ADMIN).status_code == 403
        assert k.call("GET", f"/{uuid.uuid4()}/features").status_code == 404

    def test_a_super_administrator_switches_one_on_and_it_is_audited_with_old_and_new(self):
        """@tc TC-PLT02-003-J01"""
        k = TenantKit()
        t = k.seed()
        r = k.call("PUT", f"/{t.id}/features", {"features": {"infrared": True}})
        assert r.status_code == 200 and r.json()["features"] == {"infrared": True, "standalone_liveness": False}
        assert k.call("GET", f"/{t.id}/features").json()["features"]["infrared"] is True
        event = k.audits[-1][3]
        assert event == {"event": "tenant_features_changed", "changed": ["infrared"], "from": {"infrared": False}, "to": {"infrared": True}}

    def test_a_change_that_changes_nothing_writes_no_audit_entry(self):
        """@tc TC-PLT02-004-J01"""
        k = TenantKit()
        t = k.seed()
        k.call("PUT", f"/{t.id}/features", {"features": {"infrared": True}})
        before = len(k.audits)
        assert k.call("PUT", f"/{t.id}/features", {"features": {"infrared": True}}).status_code == 200
        assert len(k.audits) == before

    def test_only_the_super_administrator_changes_and_nothing_is_written_for_the_others(self):
        """@tc TC-PLT02-003-S01"""
        k = TenantKit()
        t = k.seed()
        for headers in (SUPPORT, TENANT_ADMIN, {}):
            assert k.call("PUT", f"/{t.id}/features", {"features": {"infrared": True}}, headers=headers).status_code in (401, 403)
        assert k.features == {} and k.audits == []

    def test_a_name_that_is_not_a_capability_or_a_value_that_is_not_true_or_false_is_400_and_writes_nothing(self):
        """@tc TC-PLT02-003-E01"""
        k = TenantKit()
        t = k.seed()
        for body in ({"features": {"teleport": True}}, {"features": {"infrared": "yes"}}, {"features": {"infrared": 1}}, {"features": {}}, {"features": [True]},
                     {"infrared": True}, {"features": {"infrared": True}, "tenant_id": "x"}, {}):
            assert k.call("PUT", f"/{t.id}/features", body).status_code == 400, body
        assert k.features == {} and k.audits == []

    def test_an_offboarded_tenant_is_409_and_an_unknown_one_404(self):
        """@tc TC-PLT02-003-E02"""
        k = TenantKit()
        gone = k.seed(status="offboarded")
        assert k.call("PUT", f"/{gone.id}/features", {"features": {"infrared": True}}).status_code == 409
        assert k.call("PUT", f"/{uuid.uuid4()}/features", {"features": {"infrared": True}}).status_code == 404


class TestAllowanceRoute:
    def test_it_shows_the_allowance_the_checks_used_the_whole_percent_and_the_warning(self):
        """@tc TC-PLT02-008-J01"""
        k = TenantKit()
        t = k.seed(limits=(60, 1000))
        k.usage[t.id] = 799
        body = k.call("GET", f"/{t.id}/allowance", headers=SUPPORT).json()
        assert body == {"month": "2026-12-01", "monthly_allowance": 1000, "used": 799, "percent": 79, "warned": False}
        k.usage[t.id], _ = 800, k.raised.add(t.id)
        assert k.call("GET", f"/{t.id}/allowance").json()["percent"] == 80 and k.call("GET", f"/{t.id}/allowance").json()["warned"] is True

    def test_the_tenant_roles_are_refused_and_an_unknown_tenant_is_404(self):
        """@tc TC-PLT02-008-S01"""
        k = TenantKit()
        t = k.seed()
        assert k.call("GET", f"/{t.id}/allowance", headers=TENANT_ADMIN).status_code == 403
        assert k.call("GET", f"/{uuid.uuid4()}/allowance").status_code == 404
        assert k.call("GET", f"/{t.id}/allowance", headers={}).status_code == 401
