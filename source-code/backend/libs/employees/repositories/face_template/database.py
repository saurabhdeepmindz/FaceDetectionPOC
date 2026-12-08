"""
@file     libs/employees/repositories/face_template/database.py
@module   Device API: enrolment
@description
  PostgreSQL version of the face template repository.
  In plain words: two statements: retire the current row, then add the next one; the tenant is read from the employee row, never from the caller.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/employees/repositories/face_template/database.py
@lld-synced v0.1
@status   built
@story    US-API01-004
@subtask  ST-API01-004-BE-09
"""
import uuid
from typing import Any

from sqlalchemy import func, select, update

from libs.employees.models.employee_model import EmployeeModel
from libs.employees.models.face_template_model import DIMENSIONS, FaceTemplateModel

T, E = FaceTemplateModel, EmployeeModel


class DatabaseFaceTemplateRepository:
    """
    @class DatabaseFaceTemplateRepository
    @story US-API01-004
    @subtask ST-API01-004-BE-09
    In plain words: the old face is kept as history (not current) and the new one is current; a vector of the wrong size is refused.
    @dependencies FaceTemplateModel, EmployeeModel
    Class RTM: US-API01-004 | ST-API01-004-BE-09 | no contract
    """

    async def retire_current(self, session: Any, employee_id: str) -> int | None:
        """
        @method DatabaseFaceTemplateRepository.retire_current
        @story US-API01-004
        """
        key = uuid.UUID(employee_id)
        row = (await session.execute(select(T.version).where(T.employee_id == key, T.is_current.is_(True)))).scalar_one_or_none()
        if row is None:
            return None
        await session.execute(update(T).where(T.employee_id == key, T.is_current.is_(True)).values(is_current=False))
        return int(row)

    async def add_current(self, session: Any, employee_id: str, vector: tuple[float, ...], model_version: str, quality: dict) -> int:
        """
        @method DatabaseFaceTemplateRepository.add_current
        @story US-API01-004
        """
        if len(vector) != DIMENSIONS:
            raise ValueError(f"the vector must have {DIMENSIONS} values")
        key = uuid.UUID(employee_id)
        tenant = (await session.execute(select(E.tenant_id).where(E.id == key))).scalar_one()
        last = (await session.execute(select(func.coalesce(func.max(T.version), 0)).where(T.employee_id == key))).scalar_one()
        version = int(last) + 1
        session.add(T(tenant_id=tenant, employee_id=key, version=version, embedding=list(vector), model_version=model_version,
                      quality=quality, is_current=True))
        await session.flush()
        return version
