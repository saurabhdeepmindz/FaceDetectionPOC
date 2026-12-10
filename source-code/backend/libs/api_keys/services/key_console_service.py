"""
@file     libs/api_keys/services/key_console_service.py
@module   Session and credentials
@description
  The API key calls of the console: list, create and revoke the keys of the signed-in tenant Administrator's own tenant.
  In plain words: only a tenant Administrator, only their own tenant; the list never holds a key or a hash; the whole key is returned once, when it is made.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN05-001, US-TEN05-002, US-TEN05-003
@subtask  ST-TEN05-001-BE-01
@contract C-TEN05-01
@owasp   A01 A02 AC-SEC-TEN-05-01
"""
import re
import uuid
from collections.abc import Callable
from typing import Any

from libs.api_keys.services.key_service import MAX_LABEL, KeyService
from libs.common import ForbiddenException, InvalidRequestException, Principal, RoleCode, TenantScope

SHOW_LIMIT = 100
SCOPES = ("enroll", "recognize", "erase")
LABEL_FORM = re.compile(r"[^\x00-\x1f\x7f<>]{1,100}\Z")


class KeyConsoleService:
    """
    @class KeyConsoleService
    @story US-TEN05-001, US-TEN05-002, US-TEN05-003
    @subtask ST-TEN05-001-BE-01
    @contract C-TEN05-01
    @owasp A01 A02 AC-SEC-TEN-05-01
    In plain words: `list_keys` answers `{items}` (key id, name, scopes, state, times); `create` answers the key once; `revoke` answers `{revoked: true}`; anyone who is not a tenant Administrator of a tenant is 403;
    a name that is empty, too long or holds control characters or angle brackets, and a scope that is not `enroll` or `recognize`, is a 400; another tenant's key and an unknown key give the same 403.
    @dependencies UnitOfWorkService, KeyService, ApiKeyRepository
    Class RTM: US-TEN05-001, US-TEN05-002, US-TEN05-003 | ST-TEN05-001-BE-01 | C-TEN05-01 | A01 A02 AC-SEC-TEN-05-01
    """

    def __init__(self, unit: Any, bound: Callable[[Any], tuple[Any, KeyService]]) -> None:
        self._unit, self._bound = unit, bound

    async def list_keys(self, actor: Principal) -> dict[str, list[dict[str, Any]]]:
        tenant = self._tenant(actor)

        async def act(session: Any) -> list[dict[str, Any]]:
            repo, _ = self._bound(session)
            return [_view(k) for k in await repo.list_for_tenant(tenant, SHOW_LIMIT)]

        return {"items": (await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [act]))[0]}

    async def create(self, actor: Principal, label: object, scopes: object) -> dict[str, Any]:
        tenant = self._tenant(actor)
        if not isinstance(label, str) or LABEL_FORM.match(label.strip()) is None or len(label.strip()) > MAX_LABEL:
            raise InvalidRequestException([("label", "invalid")])
        if not isinstance(scopes, list) or not scopes or any(s not in SCOPES for s in scopes):
            raise InvalidRequestException([("scopes", "invalid")])

        async def act(session: Any) -> dict[str, Any]:
            _, service = self._bound(session)
            return await service.create(actor, label.strip(), scopes)

        return (await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [act]))[0]

    async def revoke(self, actor: Principal, key_id: object) -> dict[str, bool]:
        tenant = self._tenant(actor)

        async def act(session: Any) -> None:
            _, service = self._bound(session)
            await service.revoke(actor, key_id)  # type: ignore[arg-type]

        await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [act])
        return {"revoked": True}

    @staticmethod
    def _tenant(actor: Principal) -> uuid.UUID:
        try:
            role = int(actor.role)
            tenant = uuid.UUID(str(actor.tenant_id))
        except (TypeError, ValueError):
            raise ForbiddenException("no_tenant") from None
        if role != int(RoleCode.TENANT_ADMIN):
            raise ForbiddenException("not_tenant_admin")
        return tenant


def _view(key: Any) -> dict[str, Any]:
    stamp = lambda v: None if v is None else v.isoformat()  # noqa: E731
    return {"key_id": key.key_id, "label": key.label, "scopes": list(key.scopes or []), "status": key.status,
            "created_at": stamp(key.created_at), "last_used_at": stamp(key.last_used_at), "revoked_at": stamp(key.revoked_at)}
