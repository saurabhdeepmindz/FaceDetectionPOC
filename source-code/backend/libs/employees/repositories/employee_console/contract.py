"""
@file     libs/employees/repositories/employee_console/contract.py
@module   Employees
@description
  The contract of the employee list of the console.
  In plain words: list one page with search, filters and sort; get one; save the edited details; change the state; read the state of a group; no face template, image or vector ever leaves this contract.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN02-001, US-TEN02-002, US-TEN02-003
@subtask  ST-TEN02-001-BE-01
@contract C-TEN02-01
@owasp   A01 A03 AC-SEC-TEN-09-04
"""
import uuid
from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class EmployeeRow:
    """An employee as the console sees it: no template, no photo, no vector."""

    id: str
    employee_id: str
    name: str
    group_id: str
    group_name: str | None
    active: bool
    has_face_data: bool
    custom_details: str
    version: str


class EmployeeConsoleRepository(ABC):
    """
    @class EmployeeConsoleRepository
    @story US-TEN02-001
    @subtask ST-TEN02-001-BE-01
    In plain words: every call names the tenant; `list_page` returns up to `limit` rows; `save` and `set_active` return false when the employee is not in the tenant.
    @dependencies EmployeeRow
    Class RTM: US-TEN02-001 | ST-TEN02-001-BE-01 | C-TEN02-01
    """

    @abstractmethod
    async def list_page(self, tenant_id: uuid.UUID, *, q: str, state: str, group_id: str | None, sort: str, descending: bool, offset: int, limit: int) -> list[EmployeeRow]:
        """One page: text matched against the employee ID, the name and the group name; state all, active or deactivated."""

    @abstractmethod
    async def get(self, tenant_id: uuid.UUID, employee_uuid: uuid.UUID) -> EmployeeRow | None:
        """One employee of the tenant, or None."""

    @abstractmethod
    async def group_state(self, tenant_id: uuid.UUID, group_id: str) -> str | None:
        """`active` or `deactivated` for a group of the tenant, None when the tenant has no such group."""

    @abstractmethod
    async def save(self, tenant_id: uuid.UUID, employee_uuid: uuid.UUID, name: str, group_id: str, custom_details: str, expected_version: str) -> bool:
        """Write the name, the group and the custom details; face data is not touched. A row that changed since `expected_version` is a conflict (hint changed); a second employee with the same ID in the new group is a conflict (hint id_in_group)."""

    @abstractmethod
    async def set_active(self, tenant_id: uuid.UUID, employee_uuid: uuid.UUID, active: bool) -> bool:
        """Change only the state."""

    @abstractmethod
    async def find(self, tenant_id: uuid.UUID, group_id: str, employee_id: str) -> EmployeeRow | None:
        """The employee with this employee ID in this group of the tenant, or None (the ID is unique only inside a group)."""

    @abstractmethod
    async def attributes_of(self, tenant_id: uuid.UUID, employee_uuid: uuid.UUID) -> dict:
        """The whole details record of an employee (custom details and any key a terminal wrote); empty when there is none."""
