"""
@file     libs/employees/repositories/employee/contract.py
@module   Device API: enrolment
@description
  The contract of the employee repository: read one employee with a row lock, create, update details.
  In plain words: the enrolment service reads and writes employees only through this contract; every call is tenant-scoped.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/employees/repositories/employee/contract.py
@lld-synced v0.1
@status   built
@story    US-API01-005
@subtask  ST-API01-005-BE-02
"""

from dataclasses import dataclass
from typing import Any, Protocol

from libs.common import TenantScope


@dataclass(frozen=True)
class EmployeeRecord:
    """An employee as the enrolment sees it (no template, no photo)."""

    id: str
    group_id: str
    external_user_id: str
    full_name: str
    active: bool


class EmployeeRepository(Protocol):
    """
    @class EmployeeRepository
    @story US-API01-005
    @subtask ST-API01-005-BE-02
    In plain words: `get_for_update` finds the employee by (tenant, group, external id) and locks the row until the unit of
    work ends; `create` and `update_details` write one employee. All take the session of the open unit of work.
    @dependencies TenantScope
    Class RTM: US-API01-005 | ST-API01-005-BE-02 | no contract
    """

    async def get_for_update(self, session: Any, scope: TenantScope, group_id: str, external_user_id: str) -> EmployeeRecord | None: ...

    async def create(self, session: Any, scope: TenantScope, group_id: str, external_user_id: str, full_name: str,
                     metadata: dict) -> EmployeeRecord: ...

    async def update_details(self, session: Any, scope: TenantScope, employee_id: str, full_name: str, metadata: dict) -> EmployeeRecord: ...
