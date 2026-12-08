"""
@file     libs/employees/repositories/employee/database.py
@module   Device API: enrolment
@description
  PostgreSQL version of the employee repository.
  In plain words: every statement carries the tenant of the scope; the row is locked while the enrolment runs; a second creation of the same id is a conflict.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/employees/repositories/employee/database.py
@lld-synced v0.1
@status   built
@story    US-API01-005
@subtask  ST-API01-005-BE-03
"""
import uuid
from typing import Any

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from libs.common import TenantScope
from libs.employees.errors.duplicate_employee_exception import DuplicateEmployeeException
from libs.employees.models.employee_model import EmployeeModel
from libs.employees.repositories.employee.contract import EmployeeRecord

E = EmployeeModel


def _tenant(scope: TenantScope) -> uuid.UUID:
    if scope.is_platform or scope.tenant_id is None:
        raise ValueError("a tenant scope is needed")
    return uuid.UUID(scope.tenant_id)


def _record(row: EmployeeModel) -> EmployeeRecord:
    return EmployeeRecord(str(row.id), row.group_id, row.external_user_id, row.full_name, bool(row.is_active))


class DatabaseEmployeeRepository:
    """
    @class DatabaseEmployeeRepository
    @story US-API01-005
    @subtask ST-API01-005-BE-03
    @owasp A01 AC-SEC-API-01-16
    In plain words: finds the employee with a row lock (`FOR UPDATE`), creates one, or updates the name and details; the tenant comes
    from the scope only, so another tenant's employee is never found or changed.
    @dependencies EmployeeModel, TenantScope
    Class RTM: US-API01-005 | ST-API01-005-BE-03 | no contract | A01 AC-SEC-API-01-16
    """

    async def get_for_update(self, session: Any, scope: TenantScope, group_id: str, external_user_id: str) -> EmployeeRecord | None:
        """
        @method DatabaseEmployeeRepository.get_for_update
        @story US-API01-005
        """
        stmt = select(E).where(E.tenant_id == _tenant(scope), E.group_id == group_id, E.external_user_id == external_user_id).with_for_update()
        row = (await session.execute(stmt)).scalar_one_or_none()
        return None if row is None else _record(row)

    async def create(self, session: Any, scope: TenantScope, group_id: str, external_user_id: str, full_name: str,
                     metadata: dict) -> EmployeeRecord:
        """
        @method DatabaseEmployeeRepository.create
        @story US-API01-005
        """
        row = E(tenant_id=_tenant(scope), group_id=group_id, external_user_id=external_user_id, full_name=full_name,
                attributes=dict(metadata), is_active=True)
        session.add(row)
        try:
            await session.flush()
        except IntegrityError as exc:
            raise DuplicateEmployeeException() from exc
        return _record(row)

    async def update_details(self, session: Any, scope: TenantScope, employee_id: str, full_name: str, metadata: dict) -> EmployeeRecord:
        """
        @method DatabaseEmployeeRepository.update_details
        @story US-API01-005
        """
        stmt = select(E).where(E.id == uuid.UUID(employee_id), E.tenant_id == _tenant(scope)).with_for_update()
        row = (await session.execute(stmt)).scalar_one_or_none()
        if row is None:
            raise LookupError("employee not found in this tenant")
        row.full_name, row.attributes = full_name, dict(metadata)
        await session.flush()
        return _record(row)
