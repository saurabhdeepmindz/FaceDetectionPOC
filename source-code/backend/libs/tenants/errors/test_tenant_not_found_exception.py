"""
@file     libs/tenants/errors/test_tenant_not_found_exception.py
@module   Tenant administration
@description
  Tests of TenantNotFoundException.
  In plain words: code and status.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-003
@subtask  ST-PLT01-003-BE-01
"""
from libs.tenants.errors.tenant_not_found_exception import TenantNotFoundException


class TestTenantNotFoundException:
    def test_code_and_status(self):
        """@tc TC-PLT01-003-P01"""
        e = TenantNotFoundException()
        assert (e.code, e.http_status) == ("NOT_FOUND", 404)
