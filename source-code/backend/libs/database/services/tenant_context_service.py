"""
@file     libs/database/services/tenant_context_service.py
@module   Access control
@description
  sets app.tenant_id per transaction; bind_platform uses the audited platform role.
  In plain words: sets app.tenant_id per transaction; bind_platform uses the audited platform role.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/database/services/tenant_context_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-06
@owasp A01 AC-SEC-PLT-02
"""

from __future__ import annotations

from typing import Any

from sqlalchemy import text

from libs.common import TenantScope

# the separate, audited database role for platform wide work is fdapi_platform (assumed name, see report)


class TenantContextService:
    """
    @class TenantContextService
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-06
    @owasp A01 AC-SEC-PLT-02
    In plain words: tells the database which tenant this transaction is for (row-level security, the second lock).
    @dependencies TenantScope
    Class RTM: US-SEC01-002 | ST-SEC01-002-BE-06 | no contract | A01 AC-SEC-PLT-02
    """

    def bind(self, session: Any, scope: TenantScope) -> None:
        """
        @method TenantContextService.bind
        @story US-SEC01-002
        The tenant travels as a bound value; set_config(..., true) lasts for this transaction only.
        """
        if not isinstance(scope, TenantScope) or scope.is_platform or scope.tenant_id is None:
            raise ValueError("a tenant scope is required")
        session.execute(
            text("SELECT set_config('app.tenant_id', :tenant_id, true)"), {"tenant_id": scope.tenant_id}
        )

    def bind_platform(self, session: Any) -> None:
        """
        @method TenantContextService.bind_platform
        @story US-SEC01-002
        The caller (TenantScopeService) writes the audit entry; this only switches the role for the transaction.
        """
        if session is None:
            raise ValueError("a session is required")
        session.execute(text("SET LOCAL ROLE fdapi_platform"))
