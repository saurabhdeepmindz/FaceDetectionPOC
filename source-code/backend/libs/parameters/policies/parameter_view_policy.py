"""
@file     libs/parameters/policies/parameter_view_policy.py
@module   Tenant parameters
@description
  How a request is shown and who may do what.
  In plain words: names are shortened (`ab***@domain`); a tenant sees the decider only as 'Platform administrator'; the role rules of the tenant and platform sides are here once.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT05-004, US-PLT05-008
@subtask  ST-PLT05-004-BE-01
@contract C-PLT05-04, C-PLT05-07
@owasp   A01 A09
"""
import uuid
from typing import Any

from libs.common import ForbiddenException, Principal, RoleCode
from libs.parameters.repositories.parameter_store.contract import ParameterRequest

PLATFORM_LABEL = "Platform administrator"
STATES = ("waiting", "approved", "rejected", "withdrawn", "expired")


def short(name: str | None) -> str | None:
    """`ab***@domain` for an address; anything else as it is."""
    if name is None or "@" not in name:
        return name
    local, _, domain = name.partition("@")
    return f"{local[:2]}***@{domain}"


class ParameterViewPolicy:
    """
    @class ParameterViewPolicy
    @story US-PLT05-004, US-PLT05-008
    @subtask ST-PLT05-004-BE-01
    @contract C-PLT05-04, C-PLT05-07
    @owasp A01 A09
    In plain words: `tenant_of` is for the two tenant roles; `platform_role` says super or support; `view` is one request as shown to a tenant person or a platform person.
    @dependencies none
    Class RTM: US-PLT05-004 | ST-PLT05-004-BE-01 | C-PLT05-04 | A01 A09
    """

    @staticmethod
    def tenant_of(actor: Principal, writer: bool) -> uuid.UUID:
        """The tenant of the session; the Administrator may write, the Viewer only read; anyone else is 403."""
        try:
            role, tenant = int(actor.role), uuid.UUID(str(actor.tenant_id))  # type: ignore[arg-type]
        except (TypeError, ValueError):
            raise ForbiddenException("no_tenant") from None
        allowed = (int(RoleCode.TENANT_ADMIN),) if writer else (int(RoleCode.TENANT_ADMIN), int(RoleCode.VIEWER))
        if role not in allowed:
            raise ForbiddenException("role_not_allowed")
        return tenant

    @staticmethod
    def platform_role(actor: Principal, writer: bool) -> bool:
        """True for a Super Administrator; a Support person may only read; anyone else is 403."""
        try:
            role = int(actor.role)
        except (TypeError, ValueError):
            raise ForbiddenException("role_not_allowed") from None
        if role == int(RoleCode.PLATFORM_SUPER_ADMIN):
            return True
        if role == int(RoleCode.PLATFORM_SUPPORT) and not writer:
            return False
        raise ForbiddenException("role_not_allowed")

    @staticmethod
    def view(r: ParameterRequest, platform: bool) -> dict[str, Any]:
        decider = None
        if r.decided_by is not None:
            decider = short(r.decided_by_name) or r.decided_by if platform else (PLATFORM_LABEL if r.origin == "platform" or r.state in ("approved", "rejected") else r.decided_by)
        item: dict[str, Any] = {
            "id": r.request_id, "key": r.key, "old_value": r.old_value, "new_value": r.new_value, "reason": r.reason, "state": r.state, "origin": r.origin,
            "requested_by_id": r.requested_by, "requested_by": short(r.requested_by_name) or r.requested_by, "requested_at": r.requested_at.isoformat(),
            "decided_by_id": r.decided_by if platform else None, "decided_by": decider, "decided_at": None if r.decided_at is None else r.decided_at.isoformat(), "decision_note": r.decision_note,
        }
        if platform:
            item["tenant_id"] = str(r.tenant_id)
            item["tenant"] = r.tenant_name
        return item
