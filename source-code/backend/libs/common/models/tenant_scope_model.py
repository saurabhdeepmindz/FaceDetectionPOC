"""
@file     libs/common/models/tenant_scope_model.py
@module   Access control
@description
  tenant scope made once per request and handed to every repository.
  In plain words: tenant scope made once per request and handed to every repository.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/models/tenant_scope_model.py
@lld-synced v0.1
@status   built
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-01
"""

from __future__ import annotations

from dataclasses import dataclass


def _require_text(value: object, what: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{what} is required")
    return value


@dataclass(frozen=True)
class TenantScope:
    """
    @class TenantScope
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-01
    In plain words: the one tenant filter of a request (or the marked platform wide scope); it cannot be changed.
    @dependencies none
    Class RTM: US-SEC01-002 | ST-SEC01-002-BE-01 | no contract
    """

    tenant_id: str | None
    actor_id: str
    is_platform: bool = False

    @classmethod
    def for_tenant(cls, tenant_id: str, actor_id: str) -> TenantScope:
        """
        @method TenantScope.for_tenant
        @story US-SEC01-002
        """
        return cls(_require_text(tenant_id, "tenant"), _require_text(actor_id, "actor"), False)

    @classmethod
    def platform_wide(cls, actor_id: str) -> TenantScope:
        """
        @method TenantScope.platform_wide
        @story US-SEC01-002
        """
        return cls(None, _require_text(actor_id, "actor"), True)

    def require_same_tenant(self, other_id: str | None) -> None:
        """
        @method TenantScope.require_same_tenant
        @story US-SEC01-002
        Raises PermissionError (layer 0 has no access exceptions); TenantScopeService turns it into 403.
        """
        if self.is_platform or self.tenant_id is None or other_id != self.tenant_id:
            raise PermissionError("record belongs to another tenant")
