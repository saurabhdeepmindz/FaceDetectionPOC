"""
@file     apps/admin_api/dependencies/idempotency_dependency.py
@module   Input handling
@description
  Route guard of the admin API: reads the Idempotency-Key header of a changing request and asks the idempotency service to begin.
  In plain words: a repeated request with the same key has no second effect; a key with another body, or one still running, is a conflict.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/admin_api/dependencies/idempotency_dependency.py
@lld-synced v0.1
@status   built
@story    US-SEC01-010
@subtask  ST-SEC01-010-BE-05
@owasp   A04 AC-SEC-PLT-20
"""
import hashlib
import inspect
import re
from typing import Any

from libs.common import InvalidRequestException

HEADER = "Idempotency-Key"
CHANGING_METHODS = frozenset({"POST", "PUT", "PATCH", "DELETE"})
KEY_PATTERN = re.compile(r"[A-Za-z0-9._:-]{8,255}\Z")


class IdempotencyDependency:
    """
    @class IdempotencyDependency
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-05
    @owasp A04 AC-SEC-PLT-20
    In plain words: same class name as the device API, own file (apps never import each other).
    @dependencies IdempotencyService (injected)
    Class RTM: US-SEC01-010 | ST-SEC01-010-BE-05 | no contract | A04 AC-SEC-PLT-20
    """

    def __init__(self, service: Any, required: bool = True) -> None:
        self._service = service
        self._required = required

    async def __call__(self, request: Any, scope: Any) -> Any:
        """
        @method IdempotencyDependency.__call__
        @story US-SEC01-010
        A request that does not change anything passes. A changing request needs a key of 8 to 255 letters,
        digits and `._:-` (otherwise INVALID_REQUEST, the value is not echoed). The service gets the scope,
        the key and a SHA-256 of method, path and body; what it returns (the record, or the stored first
        result) goes back to the route.
        """
        if request.method.upper() not in CHANGING_METHODS:
            return None
        key = request.headers.get(HEADER)
        if key is None:
            if self._required:
                raise InvalidRequestException([(HEADER, "required")])
            return None
        if not KEY_PATTERN.match(key):
            raise InvalidRequestException([(HEADER, "format")])
        request_hash = self._hash(request.method, request.url.path, await request.body())
        result = self._service.begin(scope, key, request_hash)
        return await result if inspect.isawaitable(result) else result

    @staticmethod
    def _hash(method: str, path: str, body: bytes) -> str:
        digest = hashlib.sha256()
        for part in (method.upper().encode(), path.encode(), body):
            digest.update(len(part).to_bytes(8, "big"))
            digest.update(part)
        return digest.hexdigest()
