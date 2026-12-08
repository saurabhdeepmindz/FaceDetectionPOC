"""
@file     libs/tenants/ports/tenant_limits_port.py
@module   Tenant limits
@description
  EffectiveLimits and TenantLimitsPort.
  In plain words: what the device API reads about a tenant: its two limits, its switches and the checks used this month.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-004, US-PLT02-005
@subtask  ST-PLT02-005-BE-01
"""
from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class EffectiveLimits:
    """The limits in force for one tenant: requests a minute for each key, checks a month, and the capabilities that are on."""

    requests_per_minute: int
    monthly_allowance: int
    features: frozenset[str]


class TenantLimitsPort(Protocol):
    """
    @class TenantLimitsPort
    @story US-PLT02-005
    @subtask ST-PLT02-005-BE-01
    In plain words: reads the limits of one tenant and its checks this month; a failure is raised, not hidden (the callers then refuse with 503).
    @dependencies none
    Class RTM: US-PLT02-005 | ST-PLT02-005-BE-01 | no contract
    """

    async def describe(self, tenant_id: str) -> EffectiveLimits | None: ...

    async def used_this_month(self, tenant_id: str) -> int: ...
