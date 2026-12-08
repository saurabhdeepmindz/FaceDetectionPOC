"""
@file     libs/employees/services/employee_photo_service.py
@module   Employees
@description
  The console's two photo calls: enrol one employee with a photo, and replace an employee's photo.
  In plain words: the checks of the console (role, tenant, group, duplicate) come first; the photo then goes through the same enrolment
  pipeline as the device API (quality gate, live-person check, template, one transaction); the photo itself is never stored or logged.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN03-001, US-TEN03-002
@subtask  ST-TEN03-001-BE-01
@contract C-TEN03-01
@owasp   A01 A03 A04 AC-SEC-TEN-10-01
"""
import re
import uuid
from collections.abc import Callable
from dataclasses import asdict, dataclass
from typing import Any

from libs.audit import AuditAction
from libs.common import (
    ConflictException,
    ForbiddenException,
    InvalidRequestException,
    Principal,
    RoleCode,
    ServiceUnavailableException,
    TenantScope,
)
from libs.employees.errors.employee_not_found_exception import EmployeeNotFoundException
from libs.employees.repositories.employee_console.contract import EmployeeConsoleRepository, EmployeeRow

EMPLOYEE_FORM = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:@-]{0,63}\Z", re.ASCII)
GROUP_FORM = re.compile(r"[A-Za-z0-9_.-]{1,64}\Z", re.ASCII)
NAME_FORM = re.compile(r"[^\x00-\x1f\x7f<>]{1,100}\Z")
DETAILS_FORM = re.compile(r"[^\x00-\x1f\x7f<>]{0,500}\Z")
BASE64_FORM = re.compile(r"(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?\Z", re.ASCII)
MAX_PHOTO_BYTES = 5 * 1024 * 1024
MAX_PHOTO_CHARS = MAX_PHOTO_BYTES * 4 // 3 + 4
CUSTOM = "custom_details"


@dataclass(frozen=True)
class ConsoleEnrolCommand:
    """What the enrolment pipeline reads. One photo, no infrared picture, no challenge; the tenant and the person come from the session."""

    tenant_id: str
    key_id: str
    external_user_id: str
    full_name: str
    group_id: str
    photos: tuple[str, ...]
    ir_image: str | None
    challenge_id: str | None
    metadata: dict
    require_liveness: bool | None


class EmployeePhotoService:
    """
    @class EmployeePhotoService
    @story US-TEN03-001, US-TEN03-002
    @subtask ST-TEN03-001-BE-01
    @contract C-TEN03-01
    @owasp A01 A03 A04 AC-SEC-TEN-10-01
    In plain words: `enrol` and `replace` answer the employee as the list shows it. Only an Administrator of the tenant may use them; a viewer or a platform person is 403.
    The group of a new employee must be an active group of the tenant; the same employee ID already in that group is 409 (hint duplicate_id); a deactivated employee's photo is 409 (hint deactivated).
    No pipeline installed is 503 and nothing runs. A refused photo is the pipeline's own refusal (code and hint) and nothing is stored. Every success is audited by the employee and the field names only.
    @dependencies UnitOfWorkService, EmployeeConsoleRepository, the enrolment pipeline, audit writer
    Class RTM: US-TEN03-001, US-TEN03-002 | ST-TEN03-001-BE-01 | C-TEN03-01 | A01 A03 A04 AC-SEC-TEN-10-01
    """

    def __init__(self, unit: Any, bound: Callable[[Any], EmployeeConsoleRepository], pipeline_of: Callable[[], Any], audit: Any) -> None:
        self._unit, self._bound, self._pipeline_of, self._audit = unit, bound, pipeline_of, audit

    async def enrol(self, actor: Principal, employee_id: object, name: object, group_id: object, custom_details: object, image: object) -> dict[str, Any]:
        tenant = self._tenant(actor)
        if not isinstance(employee_id, str) or EMPLOYEE_FORM.match(employee_id) is None:
            raise InvalidRequestException([("employee_id", "invalid")])
        if not isinstance(name, str) or name.strip() == "" or NAME_FORM.match(name.strip()) is None:
            raise InvalidRequestException([("name", "invalid")])
        if not isinstance(group_id, str) or GROUP_FORM.match(group_id) is None:
            raise InvalidRequestException([("group_id", "invalid")])
        if not isinstance(custom_details, str) or DETAILS_FORM.match(custom_details.strip()) is None:
            raise InvalidRequestException([("custom_details", "invalid")])
        photo = _photo(image)
        pipeline = self._pipeline()
        scope = self._scope(actor, tenant)

        async def check(session: Any) -> None:
            repo = self._bound(session)
            if await repo.group_state(tenant, group_id) != "active":
                raise InvalidRequestException([("group_id", "invalid")])
            if await repo.find(tenant, group_id, employee_id) is not None:
                raise ConflictException("duplicate_id")

        await self._unit.run(scope, [check])
        metadata = {CUSTOM: custom_details.strip()} if custom_details.strip() else {}
        await pipeline.enroll(ConsoleEnrolCommand(str(tenant), str(actor.subject_id), employee_id, name.strip(), group_id, (photo,), None, None, metadata, None))

        async def read(session: Any) -> EmployeeRow | None:
            return await self._bound(session).find(tenant, group_id, employee_id)

        row = (await self._unit.run(scope, [read]))[0]
        if row is None:  # the pipeline said it stored the person; not finding them is a failure, not a success
            raise ServiceUnavailableException()
        await self._record(actor, tenant, "employee_enrolled", row.id, {"fields": ["employee_id", "name", "group_id", "photo"]})
        return asdict(row)

    async def replace(self, actor: Principal, employee_uuid: uuid.UUID, image: object) -> dict[str, Any]:
        tenant = self._tenant(actor)
        photo = _photo(image)
        pipeline = self._pipeline()
        scope = self._scope(actor, tenant)
        state: dict[str, Any] = {}

        async def load(session: Any) -> None:
            repo = self._bound(session)
            found = await repo.get(tenant, employee_uuid)
            if found is None:
                raise EmployeeNotFoundException()
            if not found.active:
                raise ConflictException("deactivated")
            state["row"], state["attributes"] = found, await repo.attributes_of(tenant, employee_uuid)

        await self._unit.run(scope, [load])
        row: EmployeeRow = state["row"]
        await pipeline.enroll(ConsoleEnrolCommand(str(tenant), str(actor.subject_id), row.employee_id, row.name, row.group_id, (photo,), None, None, dict(state["attributes"]), None))

        async def read(session: Any) -> EmployeeRow | None:
            return await self._bound(session).get(tenant, employee_uuid)

        fresh = (await self._unit.run(scope, [read]))[0]
        if fresh is None:
            raise ServiceUnavailableException()
        await self._record(actor, tenant, "employee_photo_replaced", row.id, {"fields": ["photo"]})
        return asdict(fresh)

    def assert_may_change(self, actor: Principal) -> None:
        """Refuses (403) anyone but an Administrator of a tenant; the route calls it before it builds the idempotency scope."""
        self._tenant(actor)

    def _pipeline(self) -> Any:
        found = self._pipeline_of()
        if found is None:
            raise ServiceUnavailableException()
        return found

    @staticmethod
    def _scope(actor: Principal, tenant: uuid.UUID) -> TenantScope:
        return TenantScope.for_tenant(str(tenant), str(actor.subject_id))

    @staticmethod
    def _tenant(actor: Principal) -> uuid.UUID:
        try:
            role = int(actor.role)
            tenant = uuid.UUID(str(actor.tenant_id))
        except (TypeError, ValueError):
            raise ForbiddenException("no_tenant") from None
        if role != int(RoleCode.TENANT_ADMIN):
            raise ForbiddenException("role_not_allowed")
        return tenant

    async def _record(self, actor: Principal, tenant: uuid.UUID, event: str, target: str, details: dict[str, Any]) -> None:
        await self._audit.record(actor=actor.subject_id, action=AuditAction.ADMIN_ACTION, target=target, result="success", tenant_id=tenant, details={"event": event, **details})


def _photo(image: object) -> str:
    """A photo is plain base64 text, up to 5 MB once decoded. Anything else (an address, a data URL, spaces) is refused before any work."""
    if not isinstance(image, str) or image == "" or len(image) > MAX_PHOTO_CHARS or BASE64_FORM.match(image) is None:
        raise InvalidRequestException([("image", "invalid")])
    return image
