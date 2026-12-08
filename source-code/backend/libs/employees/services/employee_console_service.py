"""
@file     libs/employees/services/employee_console_service.py
@module   Employees
@description
  The employee calls of the console: list, edit, deactivate and reactivate.
  In plain words: a tenant Administrator or Viewer reads their own tenant's employees; only an Administrator changes them; the reply never holds a face template, image or vector; another tenant's employee and an unknown one give the same 404.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN02-001, US-TEN02-002, US-TEN02-003
@subtask  ST-TEN02-001-BE-02
@contract C-TEN02-01
@owasp   A01 A03 AC-SEC-TEN-09-04
"""
import base64
import re
import uuid
from collections.abc import Callable
from dataclasses import asdict
from typing import Any

from libs.audit import AuditAction
from libs.common import (
    ConflictException,
    ForbiddenException,
    InvalidRequestException,
    Principal,
    RoleCode,
    TenantScope,
)
from libs.employees.errors.employee_not_found_exception import EmployeeNotFoundException
from libs.employees.repositories.employee_console.contract import EmployeeConsoleRepository, EmployeeRow

DEFAULT_LIMIT = 50
MAX_LIMIT = 200
MAX_Q = 100
STATES = ("all", "active", "deactivated")
SORTS = ("employee_id", "name")
GROUP_FORM = re.compile(r"[A-Za-z0-9_.-]{1,64}\Z", re.ASCII)
NAME_FORM = re.compile(r"[^\x00-\x1f\x7f<>]{1,100}\Z")
DETAILS_FORM = re.compile(r"[^\x00-\x1f\x7f<>]{0,500}\Z")
CURSOR_FORM = re.compile(r"o:(\d{1,7})\Z")




class EmployeeConsoleService:
    """
    @class EmployeeConsoleService
    @story US-TEN02-001, US-TEN02-002, US-TEN02-003
    @subtask ST-TEN02-001-BE-02
    @contract C-TEN02-01
    @owasp A01 A03 AC-SEC-TEN-09-04
    In plain words: `list_employees` answers `{items, next_cursor}`; `edit` and `set_active` answer the employee; a platform person is 403, a Viewer may only read; a bad parameter is 400 naming it;
    a group must be a group of the tenant (a deactivated group only when the employee is already in it); a row changed since it was opened is 409 (hint changed); the same ID already in the new group is 409 (hint id_in_group).
    @dependencies UnitOfWorkService, EmployeeConsoleRepository, audit writer
    Class RTM: US-TEN02-001, US-TEN02-002, US-TEN02-003 | ST-TEN02-001-BE-02 | C-TEN02-01 | A01 A03 AC-SEC-TEN-09-04
    """

    def __init__(self, unit: Any, bound: Callable[[Any], EmployeeConsoleRepository], audit: Any) -> None:
        self._unit, self._bound, self._audit = unit, bound, audit

    async def list_employees(self, actor: Principal, *, q: object = "", state: object = "all", group_id: object = None, sort: object = "employee_id", order: object = "asc",
                             limit: object = None, cursor: object = None) -> dict[str, Any]:
        tenant = self._tenant(actor, change=False)
        text = "" if q is None else q
        if not isinstance(text, str) or len(text) > MAX_Q or any(ord(c) < 32 for c in text):
            raise InvalidRequestException([("q", "invalid")])
        if state not in STATES:
            raise InvalidRequestException([("state", "invalid")])
        if group_id is not None and (not isinstance(group_id, str) or GROUP_FORM.match(group_id) is None):
            raise InvalidRequestException([("group_id", "invalid")])
        if sort not in SORTS:
            raise InvalidRequestException([("sort", "invalid")])
        if order not in ("asc", "desc"):
            raise InvalidRequestException([("order", "invalid")])
        size = _limit(limit)
        offset = _offset(cursor)

        async def act(session: Any) -> list[EmployeeRow]:
            return await self._bound(session).list_page(tenant, q=text.strip(), state=str(state), group_id=group_id, sort=str(sort), descending=order == "desc", offset=offset, limit=size + 1)

        rows = (await self._unit.run(self._scope(actor, tenant), [act]))[0]
        more = len(rows) > size
        return {"items": [_view(r) for r in rows[:size]], "next_cursor": _cursor(offset + size) if more else None}

    async def edit(self, actor: Principal, employee_id: uuid.UUID, name: object, group_id: object, custom_details: object, version: object) -> dict[str, Any]:
        tenant = self._tenant(actor, change=True)
        if not isinstance(name, str) or NAME_FORM.match(name.strip()) is None or name.strip() == "":
            raise InvalidRequestException([("name", "invalid")])
        if not isinstance(group_id, str) or GROUP_FORM.match(group_id) is None:
            raise InvalidRequestException([("group_id", "invalid")])
        if not isinstance(custom_details, str) or DETAILS_FORM.match(custom_details.strip()) is None:
            raise InvalidRequestException([("custom_details", "invalid")])
        if not isinstance(version, str) or not 1 <= len(version) <= 64:
            raise InvalidRequestException([("version", "invalid")])

        async def act(session: Any) -> dict[str, Any]:
            repo = self._bound(session)
            found = await repo.get(tenant, employee_id)
            if found is None:
                raise EmployeeNotFoundException()
            if group_id != found.group_id and await repo.group_state(tenant, group_id) != "active":
                raise InvalidRequestException([("group_id", "invalid")])
            await repo.save(tenant, employee_id, name.strip(), group_id, custom_details.strip(), version)
            changed = [f for f, a, b in (("name", found.name, name.strip()), ("group_id", found.group_id, group_id), ("custom_details", found.custom_details, custom_details.strip())) if a != b]
            await self._record(actor, tenant, "employee_edited", str(employee_id), {"fields": changed})
            return _view(await repo.get(tenant, employee_id))  # type: ignore[arg-type]

        return (await self._unit.run(self._scope(actor, tenant), [act]))[0]

    async def set_active(self, actor: Principal, employee_id: uuid.UUID, state: object) -> dict[str, Any]:
        tenant = self._tenant(actor, change=True)
        if state not in ("active", "deactivated"):
            raise InvalidRequestException([("state", "invalid")])

        async def act(session: Any) -> dict[str, Any]:
            repo = self._bound(session)
            found = await repo.get(tenant, employee_id)
            if found is None:
                raise EmployeeNotFoundException()
            if found.active is (state == "active"):
                raise ConflictException("invalid_transition")
            await repo.set_active(tenant, employee_id, state == "active")
            await self._record(actor, tenant, "employee_reactivated" if state == "active" else "employee_deactivated", str(employee_id), {})
            return _view(await repo.get(tenant, employee_id))  # type: ignore[arg-type]

        return (await self._unit.run(self._scope(actor, tenant), [act]))[0]

    @staticmethod
    def _scope(actor: Principal, tenant: uuid.UUID) -> TenantScope:
        return TenantScope.for_tenant(str(tenant), str(actor.subject_id))

    @staticmethod
    def _tenant(actor: Principal, change: bool) -> uuid.UUID:
        try:
            role = int(actor.role)
            tenant = uuid.UUID(str(actor.tenant_id))
        except (TypeError, ValueError):
            raise ForbiddenException("no_tenant") from None
        allowed = (int(RoleCode.TENANT_ADMIN),) if change else (int(RoleCode.TENANT_ADMIN), int(RoleCode.VIEWER))
        if role not in allowed:
            raise ForbiddenException("role_not_allowed")
        return tenant

    async def _record(self, actor: Principal, tenant: uuid.UUID, event: str, target: str, details: dict[str, Any]) -> None:
        await self._audit.record(actor=actor.subject_id, action=AuditAction.ADMIN_ACTION, target=target, result="success", tenant_id=tenant, details={"event": event, **details})


def _limit(value: object) -> int:
    if value is None:
        return DEFAULT_LIMIT
    try:
        size = int(str(value))
    except ValueError:
        raise InvalidRequestException([("limit", "invalid")]) from None
    if not 1 <= size <= MAX_LIMIT:
        raise InvalidRequestException([("limit", "invalid")])
    return size


def _offset(cursor: object) -> int:
    if cursor is None or cursor == "":
        return 0
    try:
        found = CURSOR_FORM.match(base64.urlsafe_b64decode(str(cursor).encode("ascii") + b"==").decode("ascii"))
    except (ValueError, UnicodeError):
        found = None
    if found is None:
        raise InvalidRequestException([("cursor", "invalid")])
    return int(found.group(1))


def _cursor(offset: int) -> str:
    return base64.urlsafe_b64encode(f"o:{offset}".encode("ascii")).decode("ascii").rstrip("=")


def _view(row: EmployeeRow) -> dict[str, Any]:
    return asdict(row)
