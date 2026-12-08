"""
@file     libs/employees/repositories/employee_console/database.py
@module   Employees
@description
  The PostgreSQL version of the employee list.
  In plain words: the group name and the 'has face data' mark come from the sites and face_templates tables by name, so no other library is imported; typed search text is escaped so % and _ are plain characters.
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
from typing import Any

from sqlalchemy import and_, column, exists, or_, select, table, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from libs.common import ConflictException
from libs.employees.models.employee_model import EmployeeModel
from libs.employees.repositories.employee_console.contract import EmployeeConsoleRepository, EmployeeRow

E = EmployeeModel
SITES = table("sites", column("tenant_id"), column("site_id"), column("name"), column("state"))
FACES = table("face_templates", column("tenant_id"), column("employee_id"), column("is_current"))
CUSTOM = "custom_details"


def _like(text: str) -> str:
    return "%" + text.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_") + "%"


def _row(e: EmployeeModel, group_name: str | None, has_face: bool) -> EmployeeRow:
    details = e.attributes.get(CUSTOM) if isinstance(e.attributes, dict) else None
    return EmployeeRow(str(e.id), e.external_user_id, e.full_name, e.group_id, group_name, bool(e.is_active), bool(has_face),
                       details if isinstance(details, str) else "", e.updated_at.isoformat())


class EmployeeConsoleDatabaseRepository(EmployeeConsoleRepository):
    """
    @class EmployeeConsoleDatabaseRepository
    @story US-TEN02-001
    @subtask ST-TEN02-001-BE-01
    @owasp A01 A03 AC-SEC-TEN-09-04
    In plain words: the PostgreSQL version of the employee list; the tenant is in every statement.
    @dependencies EmployeeModel
    Class RTM: US-TEN02-001 | ST-TEN02-001-BE-01 | C-TEN02-01 | A01 A03 AC-SEC-TEN-09-04
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    def _select(self) -> Any:
        has_face = exists().where(and_(FACES.c.employee_id == E.id, FACES.c.tenant_id == E.tenant_id, FACES.c.is_current.is_(True)))
        join = E.__table__.outerjoin(SITES, and_(SITES.c.tenant_id == E.tenant_id, SITES.c.site_id == E.group_id))
        return select(E, SITES.c.name, has_face).select_from(join)

    async def list_page(self, tenant_id: uuid.UUID, *, q: str, state: str, group_id: str | None, sort: str, descending: bool, offset: int, limit: int) -> list[EmployeeRow]:
        stmt = self._select().where(E.tenant_id == tenant_id)
        if q:
            pattern = _like(q)
            stmt = stmt.where(or_(E.external_user_id.ilike(pattern, escape="\\"), E.full_name.ilike(pattern, escape="\\"), SITES.c.name.ilike(pattern, escape="\\")))
        if state != "all":
            stmt = stmt.where(E.is_active.is_(state == "active"))
        if group_id is not None:
            stmt = stmt.where(E.group_id == group_id)
        key = E.external_user_id if sort == "employee_id" else E.full_name
        stmt = stmt.order_by(key.desc() if descending else key.asc(), E.id).offset(offset).limit(limit)
        return [_row(e, name, has) for e, name, has in (await self._session.execute(stmt)).all()]

    async def get(self, tenant_id: uuid.UUID, employee_uuid: uuid.UUID) -> EmployeeRow | None:
        found = (await self._session.execute(self._select().where(E.tenant_id == tenant_id, E.id == employee_uuid))).first()
        return None if found is None else _row(*found)

    async def group_state(self, tenant_id: uuid.UUID, group_id: str) -> str | None:
        stmt = select(SITES.c.state).where(SITES.c.tenant_id == tenant_id, SITES.c.site_id == group_id)
        return (await self._session.execute(stmt)).scalar_one_or_none()

    async def save(self, tenant_id: uuid.UUID, employee_uuid: uuid.UUID, name: str, group_id: str, custom_details: str, expected_version: str) -> bool:
        row = (await self._session.execute(select(E).where(E.tenant_id == tenant_id, E.id == employee_uuid).with_for_update())).scalar_one_or_none()
        if row is None:
            return False
        if row.updated_at.isoformat() != expected_version:
            raise ConflictException("changed")
        row.full_name, row.group_id, row.attributes = name, group_id, {**(row.attributes or {}), CUSTOM: custom_details}
        try:
            await self._session.flush()
        except IntegrityError:
            raise ConflictException("id_in_group") from None
        return True

    async def set_active(self, tenant_id: uuid.UUID, employee_uuid: uuid.UUID, active: bool) -> bool:
        result: Any = await self._session.execute(update(E).where(E.tenant_id == tenant_id, E.id == employee_uuid).values(is_active=active))
        return result.rowcount == 1

    async def find(self, tenant_id: uuid.UUID, group_id: str, employee_id: str) -> EmployeeRow | None:
        found = (await self._session.execute(self._select().where(E.tenant_id == tenant_id, E.group_id == group_id, E.external_user_id == employee_id))).first()
        return None if found is None else _row(*found)

    async def attributes_of(self, tenant_id: uuid.UUID, employee_uuid: uuid.UUID) -> dict:
        stmt = select(E.attributes).where(E.tenant_id == tenant_id, E.id == employee_uuid)
        found = (await self._session.execute(stmt)).scalar_one_or_none()
        return dict(found) if isinstance(found, dict) else {}
