"""
@file     libs/tenants/enums/test_tenant_status_enum.py
@module   Tenant administration
@description
  Tests of the tenant enums.
  In plain words: values match the table and the policy.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-001
@subtask  ST-PLT01-001-BE-09
"""
from libs.tenants.enums.tenant_status_enum import DeliveryType, TenantStatus
from libs.tenants.policies.tenant_status_policy import TenantStatusPolicy


class TestTenantEnums:
    def test_status_values_are_the_stored_texts(self):
        """@tc TC-PLT01-001-J05"""
        assert [s.value for s in TenantStatus] == ["active", "suspended", "offboarded"]

    def test_every_policy_step_uses_a_known_status(self):
        """@tc TC-PLT01-001-P05"""
        known = {s.value for s in TenantStatus}
        assert all(a in known and b in known for a, b in TenantStatusPolicy.TRANSITIONS)

    def test_delivery_types(self):
        """@tc TC-PLT01-001-J05"""
        assert {d.value for d in DeliveryType} == {"cloud_hosted", "on_premise"}
