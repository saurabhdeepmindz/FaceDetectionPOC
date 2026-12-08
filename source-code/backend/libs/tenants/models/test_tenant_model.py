"""
@file     libs/tenants/models/test_tenant_model.py
@module   Tenant administration
@description
  Tests of TenantModel.
  In plain words: table name and columns.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-001
@subtask  ST-PLT01-001-BE-08
"""
from libs.tenants.models.tenant_model import TenantModel


class TestTenantModel:
    def test_columns_of_the_list(self):
        """@tc TC-PLT01-001-J01"""
        names = {c.name for c in TenantModel.__table__.columns}
        assert {"id", "name", "status", "short_code", "display_no", "delivery_type", "region", "primary_contact", "offboarded_at", "usage_retain_until"} <= names
        assert TenantModel.__tablename__ == "tenants"

    def test_columns_of_the_base_table_are_kept(self):
        """@tc TC-PLT01-001-P01"""
        base = TenantModel.__table__.columns
        assert not base["name"].nullable and not base["status"].nullable and base["name"].type.length == 200

    def test_new_columns_wait_for_the_migration(self):
        """@tc TC-PLT01-001-P01"""
        assert all(TenantModel.__table__.columns[c].nullable for c in ("short_code", "display_no", "delivery_type", "region"))
