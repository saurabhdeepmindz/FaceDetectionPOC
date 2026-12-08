"""
@file     libs/employees/repositories/employee_console/fakes.py
@module   Employees
@description
  An in-memory employee list for the tests.
  In plain words: same behaviour as the PostgreSQL one; the test sets the groups and the rows.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN02-001
@subtask  ST-TEN02-001-BE-01
@contract C-TEN02-01
@owasp   A01 A03 AC-SEC-TEN-09-04
"""
import itertools
import uuid

from libs.common import ConflictException
from libs.employees.repositories.employee_console.contract import EmployeeConsoleRepository, EmployeeRow


class MemoryEmployeeConsoleRepository(EmployeeConsoleRepository):
    """
    @class MemoryEmployeeConsoleRepository
    @story US-TEN02-001
    @subtask ST-TEN02-001-BE-01
    In plain words: rows in a dict keyed by (tenant, id); `groups` maps (tenant, group id) to (name, state).
    @dependencies EmployeeConsoleRepository
    Class RTM: US-TEN02-001 | ST-TEN02-001-BE-01 | C-TEN02-01
    """

    def __init__(self) -> None:
        self.rows: dict[tuple[uuid.UUID, str], EmployeeRow] = {}
        self.groups: dict[tuple[uuid.UUID, str], tuple[str, str]] = {}
        self._tick = itertools.count(1)

    def put(self, tenant: uuid.UUID, employee_id: str, name: str, group_id: str, *, active: bool = True, face: bool = True, details: str = "") -> EmployeeRow:
        group = self.groups.get((tenant, group_id))
        row = EmployeeRow(str(uuid.uuid4()), employee_id, name, group_id, None if group is None else group[0], active, face, details, f"v{next(self._tick)}")
        self.rows[(tenant, row.id)] = row
        return row

    def _swap(self, tenant: uuid.UUID, old: EmployeeRow, **changes: object) -> None:
        values = {**old.__dict__, **changes, "version": f"v{next(self._tick)}"}
        self.rows[(tenant, old.id)] = EmployeeRow(**values)

    async def list_page(self, tenant_id: uuid.UUID, *, q: str, state: str, group_id: str | None, sort: str, descending: bool, offset: int, limit: int) -> list[EmployeeRow]:
        mine = [r for (t, _), r in self.rows.items() if t == tenant_id]
        if q:
            low = q.lower()
            mine = [r for r in mine if low in r.employee_id.lower() or low in r.name.lower() or low in (r.group_name or "").lower()]
        if state != "all":
            mine = [r for r in mine if r.active is (state == "active")]
        if group_id is not None:
            mine = [r for r in mine if r.group_id == group_id]
        mine.sort(key=lambda r: ((r.employee_id if sort == "employee_id" else r.name).lower(), r.id), reverse=descending)
        return mine[offset:offset + limit]

    async def get(self, tenant_id: uuid.UUID, employee_uuid: uuid.UUID) -> EmployeeRow | None:
        return self.rows.get((tenant_id, str(employee_uuid)))

    async def group_state(self, tenant_id: uuid.UUID, group_id: str) -> str | None:
        found = self.groups.get((tenant_id, group_id))
        return None if found is None else found[1]

    async def save(self, tenant_id: uuid.UUID, employee_uuid: uuid.UUID, name: str, group_id: str, custom_details: str, expected_version: str) -> bool:
        old = self.rows.get((tenant_id, str(employee_uuid)))
        if old is None:
            return False
        if old.version != expected_version:
            raise ConflictException("changed")
        if any(r.employee_id == old.employee_id and r.group_id == group_id and r.id != old.id for (t, _), r in self.rows.items() if t == tenant_id):
            raise ConflictException("id_in_group")
        group = self.groups.get((tenant_id, group_id))
        self._swap(tenant_id, old, name=name, group_id=group_id, group_name=None if group is None else group[0], custom_details=custom_details)
        return True

    async def set_active(self, tenant_id: uuid.UUID, employee_uuid: uuid.UUID, active: bool) -> bool:
        old = self.rows.get((tenant_id, str(employee_uuid)))
        if old is None:
            return False
        self._swap(tenant_id, old, active=active)
        return True

    async def find(self, tenant_id: uuid.UUID, group_id: str, employee_id: str) -> EmployeeRow | None:
        for (t, _), r in self.rows.items():
            if t == tenant_id and r.group_id == group_id and r.employee_id == employee_id:
                return r
        return None

    async def attributes_of(self, tenant_id: uuid.UUID, employee_uuid: uuid.UUID) -> dict:
        row = self.rows.get((tenant_id, str(employee_uuid)))
        extra = getattr(self, "extra_attributes", {}).get((tenant_id, str(employee_uuid)), {})
        return {**extra, **({"custom_details": row.custom_details} if row is not None and row.custom_details else {})}
