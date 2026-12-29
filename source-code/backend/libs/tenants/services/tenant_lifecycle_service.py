"""
@file     libs/tenants/services/tenant_lifecycle_service.py
@module   Tenants
@description
  Reads one tenant with its limits, changes its state and sets its limits.
  In plain words: `detail` gives the tenant and its limits; `change_status` takes the one allowed step (active to suspended, suspended to active, either to offboarded; offboarded is final) and an offboard needs the short code typed again; every step needs a written reason (3 to 300 characters) that is kept in the audit entry; `set_limits` writes both limits in range; each change is one unit of work with one audit entry that holds no address.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-004
@subtask  ST-PLT01-004-BE-01
@contract C-PLT01-04
"""
import uuid
from collections.abc import Awaitable, Callable
from typing import Any

from libs.common import ConflictException, InvalidRequestException, TenantScope
from libs.tenants.enums.tenant_status_enum import TenantStatus
from libs.tenants.errors.tenant_not_found_exception import TenantNotFoundException
from libs.tenants.policies.tenant_status_policy import TenantStatusPolicy

RPM_RANGE = (1, 6000)
ALLOWANCE_RANGE = (1, 100_000_000)
STATES = {s.value for s in TenantStatus}
REASON_LENGTH = (10, 500)
KEEP_RANGE = (1, 120)  # months a tenant's usage records are kept after offboarding; 12 unless the platform sets another per tenant (TBD-PLT01-01)


def _whole(value: object, low_high: tuple[int, int]) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and low_high[0] <= value <= low_high[1]


class TenantLifecycleService:
    """
    @class TenantLifecycleService
    @story US-PLT01-004
    @subtask ST-PLT01-004-BE-01
    @contract C-PLT01-04
    @owasp A01 A04 AC-SEC-PLT-05-03
    In plain words: a suspend or an offboard also ends every open console session of the tenant's accounts in the same unit of work. An unknown tenant is 404; a step the policy does not allow, a tenant that is offboarded, or a change that lost a race is 409; a wrong target, a wrong
    confirmation or a limit out of range is 400 and nothing is written. Repeating a change that was already made gives 409, never a second audit entry.
    @dependencies UnitOfWorkService, TenantRepository, TenantLimitsRepository, TenantStatusPolicy
    Class RTM: US-PLT01-004 | ST-PLT01-004-BE-01 | C-PLT01-04 | A01 A04 AC-SEC-PLT-05-03
    """

    def __init__(self, unit: Any, tenants: Callable[[Any], Any], limits: Callable[[Any], Any],
                 audit: Callable[[str, str, Any, dict[str, Any]], Awaitable[None]], policy: TenantStatusPolicy | None = None,
                 end_sessions: Callable[[Any, uuid.UUID], Awaitable[int]] | None = None,
                 erase_faces: Callable[[Any, uuid.UUID], Awaitable[int]] | None = None) -> None:
        self._unit, self._tenants, self._limits, self._audit, self._policy = unit, tenants, limits, audit, policy or TenantStatusPolicy()
        self._end_sessions, self._erase_faces = end_sessions, erase_faces

    async def detail(self, scope: TenantScope, tenant_id: uuid.UUID) -> tuple[Any, Any]:
        """The tenant and its limits row (None when it has none)."""
        got: list[tuple[Any, Any]] = []

        async def read(session: Any) -> None:
            tenant = await self._tenants(session).get_by_id(tenant_id)
            if tenant is None:
                raise TenantNotFoundException()
            got.append((tenant, await self._limits(session).get(tenant_id)))

        await self._unit.run(scope, [read])
        return got[0]

    async def change_status(self, scope: TenantScope, actor: str, tenant_id: uuid.UUID, target: object, confirm: object = None, reason: object = None) -> None:
        """Takes the one allowed step (read the tenant again with `detail` to show it); the written reason is required and goes into the audit entry."""
        if not isinstance(target, str) or target not in STATES:
            raise InvalidRequestException([("status", "invalid")])
        text = reason.strip() if isinstance(reason, str) else ""
        if not REASON_LENGTH[0] <= len(text) <= REASON_LENGTH[1]:
            raise InvalidRequestException([("reason", "required" if not text else "length")])
        done: list[str] = []
        erased: list[int] = []

        async def act(session: Any) -> None:
            repo = self._tenants(session)
            tenant = await repo.get_by_id(tenant_id)
            if tenant is None:
                raise TenantNotFoundException()
            self._policy.assert_allowed(tenant.status, target)
            if target == TenantStatus.OFFBOARDED.value and (not isinstance(confirm, str) or confirm.strip().lower() != str(tenant.short_code).lower()):
                raise InvalidRequestException([("confirm", "short code does not match")])
            if not await repo.update_status(tenant_id, tenant.status, target, int(getattr(tenant, "keep_months", None) or 12)):
                raise ConflictException()
            done.append(str(tenant.status))
            if self._end_sessions is not None and target in (TenantStatus.SUSPENDED.value, TenantStatus.OFFBOARDED.value):
                done.append(str(await self._end_sessions(session, tenant_id)))  # the console sessions of the tenant's accounts end with the state change
            if self._erase_faces is not None and target == TenantStatus.OFFBOARDED.value:
                erased.append(await self._erase_faces(session, tenant_id))  # owner rule: the storage of face data is deleted at offboarding

        await self._unit.run(scope, [act])
        await self._audit(actor, str(tenant_id), tenant_id, {"event": "tenant_status_changed", "from": done[0], "to": target, "reason": text, **({"sessions_ended": int(done[1])} if len(done) > 1 else {}), **({"face_rows_erased": erased[0]} if erased else {})})

    async def set_keep_months(self, scope: TenantScope, actor: str, tenant_id: uuid.UUID, months: object) -> int:
        """Writes how many months the usage records of this tenant are kept after offboarding; for an offboarded tenant the keep date moves too."""
        if not _whole(months, KEEP_RANGE):
            raise InvalidRequestException([("keep_months", "range")])

        async def act(session: Any) -> None:
            if not await self._tenants(session).set_keep_months(tenant_id, int(months)):  # type: ignore[call-overload]
                raise TenantNotFoundException()

        await self._unit.run(scope, [act])
        await self._audit(actor, str(tenant_id), tenant_id, {"event": "tenant_keep_period_changed", "keep_months": months})
        return int(months)  # type: ignore[call-overload]

    async def set_limits(self, scope: TenantScope, actor: str, tenant_id: uuid.UUID, requests_per_minute: object, monthly_allowance: object) -> dict[str, int]:
        """Writes both limits; returns them."""
        problems = []
        if not _whole(requests_per_minute, RPM_RANGE):
            problems.append(("requests_per_minute", "range"))
        if not _whole(monthly_allowance, ALLOWANCE_RANGE):
            problems.append(("monthly_allowance", "range"))
        if problems:
            raise InvalidRequestException(problems)

        async def act(session: Any) -> None:
            tenant = await self._tenants(session).get_by_id(tenant_id)
            if tenant is None:
                raise TenantNotFoundException()
            if tenant.status == TenantStatus.OFFBOARDED.value:
                raise ConflictException()
            if not await self._limits(session).update(tenant_id, int(requests_per_minute), int(monthly_allowance)):  # type: ignore[call-overload]
                raise TenantNotFoundException()

        await self._unit.run(scope, [act])
        await self._audit(actor, str(tenant_id), tenant_id, {"event": "tenant_limits_changed", "requests_per_minute": requests_per_minute, "monthly_allowance": monthly_allowance})
        return {"requests_per_minute": int(requests_per_minute), "monthly_allowance": int(monthly_allowance)}  # type: ignore[call-overload]

    async def delete_tenant(self, scope: TenantScope, actor: str, tenant_id: uuid.UUID, confirm: object = None, reason: object = None) -> int:
        """Permanently deletes a tenant and all of its child data after verifying its short code; records an audit entry without personal data."""
        if not isinstance(confirm, str) or not confirm.strip():
            raise InvalidRequestException([("confirm", "short code does not match")])
        if reason is not None and not isinstance(reason, str):
            raise InvalidRequestException([("reason", "invalid")])
        text = reason.strip() if isinstance(reason, str) else ""
        if len(text) > REASON_LENGTH[1]:
            raise InvalidRequestException([("reason", "length")])
        removed: list[tuple[str, int]] = []

        async def act(session: Any) -> None:
            repo = self._tenants(session)
            tenant = await repo.get_by_id(tenant_id)
            if tenant is None:
                raise TenantNotFoundException()
            if confirm.strip().lower() != str(tenant.short_code).lower():
                raise InvalidRequestException([("confirm", "short code does not match")])
            count = await repo.hard_delete(tenant_id)
            if count < 0:
                raise TenantNotFoundException()
            removed.append((str(tenant.short_code), count))

        await self._unit.run(scope, [act])
        short_code, count = removed[0]
        await self._audit(actor, str(tenant_id), tenant_id, {"event": "tenant_deleted", "short_code": short_code, "reason": text or "Deleted by platform super administrator", "rows_deleted": count})
        return count
