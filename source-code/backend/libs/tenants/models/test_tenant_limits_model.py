"""
@file     libs/tenants/models/test_tenant_limits_model.py
@module   Tenant administration
@description
  Tests of TenantLimitsModel.
  In plain words: columns and the link to the tenant.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-04
"""
from libs.tenants.models.tenant_limits_model import TenantLimitsModel


class TestTenantLimitsModel:
    def test_columns(self):
        """@tc TC-PLT01-002-J03"""
        cols = TenantLimitsModel.__table__.columns
        assert {"tenant_id", "requests_per_minute", "monthly_allowance", "updated_at"} <= set(cols.keys())
        assert not cols["requests_per_minute"].nullable and not cols["monthly_allowance"].nullable

    def test_one_row_a_tenant(self):
        """@tc TC-PLT01-002-P03"""
        assert [c.name for c in TenantLimitsModel.__table__.primary_key.columns] == ["tenant_id"]
        assert next(iter(TenantLimitsModel.__table__.columns["tenant_id"].foreign_keys)).target_fullname == "tenants.id"
