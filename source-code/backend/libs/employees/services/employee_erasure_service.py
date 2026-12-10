"""
@file     libs/employees/services/employee_erasure_service.py
@module   Privacy
@description
  Erases one person's face data and record: from the device door (by outside id) and from the console (by internal id).
  In plain words: all or nothing; the person, every face version and the link are removed in one transaction and a deletion record is written; asking again gives not found; the audit entry holds the ids only, never a name.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API07-001, US-API07-002, US-API07-003, US-API07-004
@subtask  ST-API07-003-BE-05
@owasp    A01 A09
"""
import re
import uuid
from collections.abc import Callable
from typing import Any

from libs.audit import AuditAction
from libs.common import ForbiddenException, InvalidRequestException, Principal, RoleCode, TenantScope
from libs.employees.errors.employee_not_found_exception import EmployeeNotFoundException
from libs.employees.repositories.employee_erasure.contract import EmployeeErasureRepository

ID_FORM = re.compile(r"[A-Za-z0-9_.@-]{1,64}\Z", re.ASCII)
GROUP_FORM = re.compile(r"[A-Za-z0-9_.-]{1,64}\Z", re.ASCII)
DEFAULT_GROUP = "default"


class EmployeeErasureService:
    """
    @class EmployeeErasureService
    @story US-API07-001, US-API07-002, US-API07-003, US-API07-004
    @subtask ST-API07-003-BE-05
    @owasp A01 A09
    In plain words: `erase_by_outside_id` serves the device door and `erase_by_id` the console (Tenant Administrator only); both answer the deletion record id; another tenant's person and an unknown one both give the same 404.
    @dependencies UnitOfWorkService, EmployeeErasureRepository, audit writer
    Class RTM: US-API07-001, US-API07-002, US-API07-003, US-API07-004 | ST-API07-003-BE-05 | no contract | A01 A09
    """

    def __init__(self, unit: Any, bound: Callable[[Any], EmployeeErasureRepository], audit: Any) -> None:
        self._unit, self._bound, self._audit = unit, bound, audit

    async def erase_by_outside_id(self, tenant_id: uuid.UUID, requested_by: str, external_user_id: object, group_id: object = None) -> str:
        if not isinstance(external_user_id, str) or ID_FORM.match(external_user_id) is None:
            raise InvalidRequestException([("external_user_id", "invalid")])
        group = DEFAULT_GROUP if group_id in (None, "") else group_id
        if not isinstance(group, str) or GROUP_FORM.match(group) is None:
            raise InvalidRequestException([("group_id", "invalid")])

        async def act(session: Any) -> str:
            repo = self._bound(session)
            found = await repo.find(tenant_id, group, external_user_id)
            if found is None:
                raise EmployeeNotFoundException()
            return await self._erase(repo, tenant_id, found, requested_by, "device")

        return (await self._unit.run(TenantScope.for_tenant(str(tenant_id), requested_by), [act]))[0]

    async def erase_by_id(self, actor: Principal, employee_uuid: uuid.UUID) -> str:
        try:
            role, tenant = int(actor.role), uuid.UUID(str(actor.tenant_id))
        except (TypeError, ValueError):
            raise ForbiddenException("no_tenant") from None
        if role != int(RoleCode.TENANT_ADMIN):
            raise ForbiddenException("role_not_allowed")

        async def act(session: Any) -> str:
            repo = self._bound(session)
            if await repo.identity_of(tenant, employee_uuid) is None:
                raise EmployeeNotFoundException()
            return await self._erase(repo, tenant, employee_uuid, str(actor.subject_id), "console")

        return (await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [act]))[0]

    async def erase_tenant_faces(self, session: Any, tenant_id: uuid.UUID) -> int:
        """For the offboarding of a tenant: runs inside the caller's unit of work; every face version goes, the people stay inactive."""
        return await self._bound(session).erase_all_faces(tenant_id)

    async def _erase(self, repo: EmployeeErasureRepository, tenant: uuid.UUID, employee_uuid: uuid.UUID, by: str, channel: str) -> str:
        record = str(await repo.erase(tenant, employee_uuid, by, channel))
        await self._audit.record(actor=by, action=AuditAction.ADMIN_ACTION, target=record, result="success", tenant_id=tenant,
                                 details={"event": "employee_data_erased", "channel": channel})
        return record
