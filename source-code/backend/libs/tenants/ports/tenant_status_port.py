"""
@file     libs/tenants/ports/tenant_status_port.py
@module   Device API: enrolment
@description
  The port that tells the status of a tenant.
  In plain words: `describe(tenant_id)` returns the status and the sandbox mark, or None when the tenant is not known.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/tenants/ports/tenant_status_port.py
@lld-synced v0.1
@status   built
@story    US-API01-007
@subtask  ST-API01-007-BE-07
@owasp   A01 AC-SEC-API-01-03
"""
from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class TenantState:
    """The status of a tenant (active, suspended, offboarded) and whether it is the sandbox tenant of test keys."""

    status: str
    sandbox: bool = False


class TenantStatusPort(Protocol):
    """
    @class TenantStatusPort
    @story US-API01-007
    @subtask ST-API01-007-BE-07
    In plain words: reads the state of one tenant; a failure is raised, not hidden.
    @dependencies none
    Class RTM: US-API01-007 | ST-API01-007-BE-07 | no contract
    """

    async def describe(self, tenant_id: str) -> TenantState | None: ...
