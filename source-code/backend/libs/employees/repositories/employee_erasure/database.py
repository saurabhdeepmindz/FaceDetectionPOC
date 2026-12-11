"""
@file     libs/employees/repositories/employee_erasure/database.py
@module   Privacy
@description
  PostgreSQL version of the erasure repository.
  In plain words: three statements in the caller's transaction: face rows, the person, the record; the tenant is in every statement.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API07-003
@subtask  ST-API07-003-BE-04
@owasp    A01
"""
import uuid

from sqlalchemy import column, delete, select, table, update
from sqlalchemy.ext.asyncio import AsyncSession

from libs.employees.models.deletion_record_model import DeletionRecordModel
from libs.employees.models.employee_model import EmployeeModel
from libs.employees.models.face_template_model import FaceTemplateModel
from libs.employees.repositories.employee_erasure.contract import EmployeeErasureRepository

E, T, D = EmployeeModel, FaceTemplateModel, DeletionRecordModel
HELD_PHOTOS = table("upload_job_photos", column("tenant_id"))  # photos of a bulk upload that is not finished (sealed); a table, not the model, so this library stays below bulk_upload


CHECK_LOG = table("check_log", column("tenant_id"), column("group_id"), column("external_user_id"))  # R127: earlier checks hold the person's outside ID; erasing the person clears it (the one column the application may update)


class EmployeeErasureDatabaseRepository(EmployeeErasureRepository):
    """
    @class EmployeeErasureDatabaseRepository
    @story US-API07-003
    @subtask ST-API07-003-BE-04
    @owasp A01
    In plain words: the face rows are deleted first, then the person; if any step fails the caller's transaction rolls everything back.
    @dependencies EmployeeModel, FaceTemplateModel, DeletionRecordModel
    Class RTM: US-API07-003 | ST-API07-003-BE-04 | no contract | A01
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def find(self, tenant_id: uuid.UUID, group_id: str, external_user_id: str) -> uuid.UUID | None:
        stmt = select(E.id).where(E.tenant_id == tenant_id, E.group_id == group_id, E.external_user_id == external_user_id)
        return (await self._session.execute(stmt)).scalar_one_or_none()

    async def identity_of(self, tenant_id: uuid.UUID, employee_uuid: uuid.UUID) -> tuple[str, str] | None:
        found = (await self._session.execute(select(E.group_id, E.external_user_id).where(E.tenant_id == tenant_id, E.id == employee_uuid))).first()
        return None if found is None else (found[0], found[1])

    async def erase_all_faces(self, tenant_id: uuid.UUID) -> int:
        removed = await self._session.execute(delete(T).where(T.tenant_id == tenant_id))
        held = await self._session.execute(delete(HELD_PHOTOS).where(HELD_PHOTOS.c.tenant_id == tenant_id))
        await self._session.execute(update(E).where(E.tenant_id == tenant_id).values(is_active=False))
        await self._session.execute(update(CHECK_LOG).where(CHECK_LOG.c.tenant_id == tenant_id).values(external_user_id=None))
        return int(removed.rowcount or 0) + int(held.rowcount or 0)

    async def erase(self, tenant_id: uuid.UUID, employee_uuid: uuid.UUID, requested_by: str, channel: str) -> uuid.UUID:
        who = (await self._session.execute(select(E.group_id, E.external_user_id).where(E.tenant_id == tenant_id, E.id == employee_uuid))).one()
        await self._session.execute(delete(T).where(T.tenant_id == tenant_id, T.employee_id == employee_uuid))
        await self._session.execute(delete(E).where(E.tenant_id == tenant_id, E.id == employee_uuid))
        await self._session.execute(update(CHECK_LOG).where(CHECK_LOG.c.tenant_id == tenant_id, CHECK_LOG.c.group_id == who[0], CHECK_LOG.c.external_user_id == who[1]).values(external_user_id=None))
        record = D(tenant_id=tenant_id, group_id=who[0], external_user_id=who[1], requested_by=requested_by, channel=channel)
        self._session.add(record)
        await self._session.flush()
        return record.id
