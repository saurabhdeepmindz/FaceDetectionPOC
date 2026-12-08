"""
@file     libs/database/services/tenant_scoped_query_service.py
@module   Access control
@description
  adds the tenant filter and refuses a missing scope.
  In plain words: adds the tenant filter and refuses a missing scope. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/database/services/tenant_scoped_query_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-05
"""

from __future__ import annotations

from typing import Any

from libs.common import TenantScope
from libs.database.services.tenant_context_service import TenantContextService


class TenantScopedQueryService:
    """
    @class TenantScopedQueryService
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-05
    @owasp A01 AC-SEC-PLT-02
    In plain words: adds the tenant filter and refuses a missing scope.
    @dependencies TenantContextService.bind, TenantScope
    Class RTM: US-SEC01-002 | ST-SEC01-002-BE-05 | no contract | A01 AC-SEC-PLT-02
    """

    def __init__(self, context: TenantContextService | None = None) -> None:
        self._context = context or TenantContextService()

    def apply(self, statement: Any, model: Any, scope: TenantScope | None) -> Any:
        """
        @method TenantScopedQueryService.apply
        @story US-SEC01-002
        Adds `tenant_id = :tenant` (a bound value) to a select, update or delete; refuses no scope, a platform
        wide scope, or a model without a tenant column. The statement is never returned unfiltered.
        """
        if not isinstance(scope, TenantScope) or scope.is_platform or not scope.tenant_id:
            raise ValueError("a tenant scope is required")
        column = getattr(model, "tenant_id", None)
        if column is None:
            raise ValueError("the table has no tenant column")
        return statement.where(column == scope.tenant_id)

    def bind(self, session: Any, scope: TenantScope) -> None:
        """
        @method TenantScopedQueryService.bind
        @story US-SEC01-002
        Sets `app.tenant_id` for this transaction: the second lock, row-level security under the filter.
        """
        self._context.bind(session, scope)
