"""
@file     libs/tenants/repositories/tenant_status/contract.py
@module   Platform tenants
@description  The contract of the tenant status store is the TenantStatusPort of the library.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API01-007
@subtask  ST-API01-007-BE-07
"""
from libs.tenants.ports.tenant_status_port import TenantState, TenantStatusPort

__all__ = ["TenantState", "TenantStatusPort"]
