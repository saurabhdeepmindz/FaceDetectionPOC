"""
@file     libs/database/services/idempotency_guard_service.py
@module   Input handling
@description
  IdempotencyGuard.
  In plain words: wraps IdempotencyService around one action: the first call runs it, a repeat gets the stored first answer.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-10
@contract C-PLT01-02
"""
import hashlib
import json
from collections.abc import Awaitable, Callable
from typing import Any

from libs.common import TenantScope
from libs.database.services.idempotency_service import IdempotencyService


class IdempotencyGuard:
    """
    @class IdempotencyGuard
    @story US-PLT01-002
    @subtask ST-PLT01-002-BE-10
    @contract C-PLT01-02
    In plain words: `run_once(scope, key, body, action)` runs `action` once for a key. The same key and body again returns the stored first
    result and runs nothing; another body for the key, or a run still going, is a conflict (409). A failed action frees the key.
    @dependencies IdempotencyService
    Class RTM: US-PLT01-002 | ST-PLT01-002-BE-10 | C-PLT01-02
    """

    def __init__(self, service: IdempotencyService) -> None:
        self._service = service

    async def run_once(
        self, scope: TenantScope, key: str, body: dict[str, Any], action: Callable[[], Awaitable[dict[str, Any]]]
    ) -> tuple[dict[str, Any], bool]:
        """Returns (result, replayed): replayed is True when the stored first result was returned."""
        digest = hashlib.sha256(json.dumps(body, sort_keys=True, default=str, separators=(",", ":")).encode("utf-8")).hexdigest()
        outcome = await self._service.begin(scope, key, digest)
        if not outcome.first:
            return dict(outcome.response or {}), True
        try:
            result = await action()
        except BaseException:
            await self._service.fail(outcome.record)
            raise
        await self._service.complete(outcome.record, result)
        return result, False
