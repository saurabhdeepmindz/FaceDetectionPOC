"""
@file     apps/recognition_api/dependencies/idempotency_dependency.py
@module   Input handling
@description
  Route dependency for create actions: reads Idempotency-Key, hashes method, route template and body, claims the key through IdempotencyService.
  In plain words: a create route calls this first; it returns whether this call is the first or a repeat, and the stored answer for a repeat.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/dependencies/idempotency_dependency.py
@lld-synced v0.1
@status   built
@story    US-SEC01-010
@subtask  ST-SEC01-010-BE-04
@owasp   A04 AC-SEC-PLT-20
"""
import hashlib

from fastapi import Request

from libs.common import InvalidRequestException, TenantScope
from libs.database import IdempotencyOutcome, IdempotencyService

HEADER = "Idempotency-Key"


class IdempotencyDependency:
    """
    @class IdempotencyDependency
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-04
    @owasp A04 AC-SEC-PLT-20
    In plain words: reads the key, claims it for this tenant and this exact request, and tells the route if it is the first call.
    @dependencies IdempotencyService.begin
    Class RTM: US-SEC01-010 | ST-SEC01-010-BE-04 | no contract | A04 AC-SEC-PLT-20
    """

    def __init__(self, service: IdempotencyService, required: bool = True) -> None:
        self._service, self._required = service, required

    async def __call__(self, request: Request, scope: TenantScope) -> IdempotencyOutcome | None:
        """
        @method IdempotencyDependency.__call__
        @story US-SEC01-010
        With no header: refused (400, field name only) when the route requires one, otherwise None (the route runs
        as before). With a header: the outcome of `IdempotencyService.begin`; the route runs the action only when
        `first` is True, then calls `complete` (or `fail`). The outcome is also kept on `request.state`.
        """
        key = request.headers.get(HEADER)
        if key is None:
            if self._required:
                raise InvalidRequestException([(HEADER, "required")])
            return None
        route = getattr(request.scope.get("route"), "path", None) or request.url.path
        digest = self.request_hash(request.method, route, await request.body())
        outcome = await self._service.begin(scope, key, digest)
        request.state.idempotency = outcome
        return outcome

    @staticmethod
    def request_hash(method: str, route: str, body: bytes) -> str:
        """SHA-256 of the method, the route template and the body, so a key is tied to one exact request."""
        return hashlib.sha256(f"{method} {route}\n".encode() + body).hexdigest()
