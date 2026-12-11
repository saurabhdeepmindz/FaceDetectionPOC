"""
@file     apps/recognition_api/dependencies/api_key_dependency.py
@module   Access control
@description
  Access control: guards on every route, public list and refuse when a check fails.
  In plain words: Access control: guards on every route, public list and refuse when a check fails. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/dependencies/api_key_dependency.py
@lld-synced v0.1
@status   built
@story    US-SEC01-001
@subtask  ST-SEC01-001-BE-08
"""

from typing import Any

from fastapi import Request

from libs.common import ForbiddenException, Principal, UnauthorizedException


class ApiKeyDependency:
    """
    @class ApiKeyDependency
    @story US-SEC01-001
    @subtask ST-SEC01-001-BE-08
    @owasp A01 AC-SEC-PLT-01
    In plain words: the route guard of the device API; reads X-API-Key and asks the access guard once.
    @dependencies AccessGuardService.authorize_key
    Class RTM: US-SEC01-001 | ST-SEC01-001-BE-08 | no contract | A01 AC-SEC-PLT-01
    """

    is_access_guard = True  # the route inventory looks for this mark
    HEADER = "X-API-Key"

    SIGNED_HEADERS = ("X-Device-Key-Id", "X-Timestamp", "X-Signature")

    def __init__(self, guard: Any, permission: str, signed: Any = None, refuse: Any = None) -> None:
        self._guard, self._permission = guard, permission
        self._signed, self._refuse = signed, refuse  # optional: the signed-request check and the refusal recorder

    async def __call__(self, request: Request) -> Principal:
        """
        @method ApiKeyDependency.__call__
        @story US-SEC01-001
        One call to `AccessGuardService.authorize_key`; a missing header goes in as None and is refused there.
        The principal is kept on `request.state` for the tenant dependency.
        """
        if self._signed is not None and request.headers.get("X-Signature") is not None:
            return await self._signed_call(request)
        guard = self._guard if hasattr(self._guard, "authorize_key") else self._guard()
        principal = await guard.authorize_key(request.headers.get(self.HEADER), self._permission, _context(request))
        request.state.principal = principal
        return principal

    async def _signed_call(self, request: Request) -> Principal:
        """
        @method ApiKeyDependency._signed_call
        @story US-API10-009
        A call with X-Signature is checked as a signed request (the device key is not sent); it needs the same permission as a key call, and a refusal is recorded like a wrong key.
        """
        h = request.headers
        query = request.url.query
        path = request.url.path + (f"?{query}" if query else "")
        try:
            principal = await self._signed.authenticate(h.get("X-Device-Key-Id"), h.get("X-Timestamp"), h.get("X-Signature"), request.method, path, await request.body())
            if not principal.has_scope(str(self._permission)):
                raise ForbiddenException("key_without_scope")
        except (UnauthorizedException, ForbiddenException) as exc:
            if self._refuse is not None:
                await self._refuse(exc.reason or exc.code, _context(request))
            raise
        request.state.principal = principal
        return principal


def _context(request: Request) -> dict[str, str]:
    """Route template (not the raw path, so ids do not blow up the counter), method, request id and the caller address (used only to count wrong keys)."""
    route = request.scope.get("route")
    client = getattr(request, "client", None)
    return {"route": getattr(route, "path", "unmatched"), "method": request.method,
            "request_id": str(getattr(request.state, "request_id", "")), "source": getattr(client, "host", None) or "-"}
