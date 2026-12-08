"""
@file     libs/access/services/access_guard_service.py
@module   Access control
@description
  Access control: guards on every route, public list and refuse when a check fails.
  In plain words: Access control: guards on every route, public list and refuse when a check fails. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/access/services/access_guard_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-001
@subtask  ST-SEC01-001-BE-05
@contract C-SEC01-01
"""

import contextlib
from typing import Any

from libs.access.policies.role_permission_policy import RolePermissionPolicy
from libs.access.services.refusal_recorder_service import RefusalRecorderService
from libs.common import (
    ForbiddenException,
    Principal,
    RoleCode,
    ServiceUnavailableException,
    UnauthorizedException,
)

CHECK_FAILED = "check_failed"
_REFUSALS = (UnauthorizedException, ForbiddenException)


class AccessGuardService:
    """
    @class AccessGuardService
    @story US-SEC01-001
    @subtask ST-SEC01-001-BE-05
    @contract C-SEC01-01
    @owasp A01 AC-SEC-PLT-01
    @owasp A04 AC-SEC-PLT-23
    In plain words: Access control: guards on every route, public list and refuse when a check fails.
    @dependencies AuditService.record, MetricsService.count_refusal, RolePermissionPolicy.require, SecurityLogService.refusal
    Class RTM: US-SEC01-001 | ST-SEC01-001-BE-05 | C-SEC01-01 | A01 AC-SEC-PLT-01; A04 AC-SEC-PLT-23
    """

    def __init__(self, key_authentication: Any, session_authentication: Any,
                 role_policy: RolePermissionPolicy, recorder: RefusalRecorderService) -> None:
        self._key_auth, self._session_auth = key_authentication, session_authentication
        self._policy, self._recorder = role_policy, recorder

    async def authorize_key(self, raw_key: object, permission: str, request_ctx: Any = None) -> Principal:
        """
        @method AccessGuardService.authorize_key
        @story US-SEC01-001
        Authenticates the key and requires the permission as one of the key's scopes. A deliberate refusal (401, 403)
        is recorded and raised as it is; any other error is recorded and becomes the 503 refusal. Never returns on error.
        """
        try:
            principal = await self._key_auth.authenticate(raw_key)
            if not principal.has_scope(str(permission)):
                raise ForbiddenException("key_without_scope")
            return principal
        except _REFUSALS as exc:
            await self.refuse(exc.reason or exc.code, request_ctx)
            raise
        except Exception as exc:
            await self.refuse(CHECK_FAILED, request_ctx)
            raise ServiceUnavailableException() from exc

    async def authorize_session(self, token: object, permission: str, route_tenant_id: str | None,
                                request_ctx: Any = None) -> Principal:
        """
        @method AccessGuardService.authorize_session
        @story US-SEC01-001
        Authenticates the session, asks the role policy, and keeps a tenant user on the route's own tenant
        (platform roles are exempt). Same refusal rules as `authorize_key`.
        """
        try:
            principal = await self._session_auth.authenticate(token)
            self._policy.require(principal.role, permission)
            self._require_tenant(principal, route_tenant_id)
            return principal
        except _REFUSALS as exc:
            await self.refuse(exc.reason or exc.code, request_ctx)
            raise
        except Exception as exc:
            await self.refuse(CHECK_FAILED, request_ctx)
            raise ServiceUnavailableException() from exc

    async def refuse(self, reason: str, request_ctx: Any) -> None:
        """
        @method AccessGuardService.refuse
        @story US-SEC01-001
        Writes the log line, the audit entry and the counter, each best effort. A failure here is swallowed: the
        caller raises the refusal either way, so a broken log can never turn a refusal into an allow.
        """
        with contextlib.suppress(Exception):
            await self._recorder.record(reason, request_ctx)

    @staticmethod
    def _require_tenant(principal: Principal, route_tenant_id: str | None) -> None:
        if route_tenant_id is None or RoleCode(int(principal.role or 0)).is_platform():
            return
        if principal.tenant_id != route_tenant_id:
            raise ForbiddenException("other_tenant")
