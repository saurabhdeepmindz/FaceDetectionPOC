"""
@file     libs/tenants/repositories/tenant_limits_reader/contract.py
@module   Tenant limits
@description
  The contract of the limit reader of the device API.
  In plain words: it is the TenantLimitsPort (limits, switches and checks used this month of one tenant); the PostgreSQL version is in database.py.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-004, US-PLT02-005
@subtask  ST-PLT02-004-BE-01
"""
from libs.tenants.ports.tenant_limits_port import EffectiveLimits, TenantLimitsPort

TenantLimitsReader = TenantLimitsPort

__all__ = ["EffectiveLimits", "TenantLimitsPort", "TenantLimitsReader"]
