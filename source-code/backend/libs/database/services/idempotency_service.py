"""
@file     libs/database/services/idempotency_service.py
@module   Input handling
@description
  Makes a repeated action have no second effect: the first request runs, a repeat gets the first result, a changed body or a request still running is a conflict.
  In plain words: one key, one effect: send it twice and the second answer is the first answer.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/database/services/idempotency_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-010
@subtask  ST-SEC01-010-BE-01
@owasp   A04 AC-SEC-PLT-20
"""
import hmac
import json
import re
import uuid
from dataclasses import dataclass
from datetime import timedelta
from typing import Any

from libs.common import ClockService, ConflictException, InvalidRequestException, TenantScope
from libs.database.models.idempotency_key_model import DONE
from libs.database.repositories.idempotency_key.contract import IdempotencyKeyRepository

KEY_PATTERN = re.compile(r"[A-Za-z0-9._:-]{8,255}\Z")
HASH_PATTERN = re.compile(r"[0-9a-f]{64}\Z")
PLATFORM_NAMESPACE = uuid.UUID(int=0)  # platform-wide actions (for example create tenant) keep their keys here
TTL_HOURS = 24
MAX_RESPONSE_BYTES = 64 * 1024


@dataclass(frozen=True)
class IdempotencyRecord:
    """The key of one action: who, which key, which body (as a hash)."""

    tenant_id: uuid.UUID
    key: str
    request_hash: str


@dataclass(frozen=True)
class IdempotencyOutcome:
    """`first` is True when the action must run now; otherwise `response` is the stored first result."""

    first: bool
    record: IdempotencyRecord
    response: dict[str, Any] | None = None


class IdempotencyService:
    """
    @class IdempotencyService
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-01
    @owasp A04 AC-SEC-PLT-20
    In plain words: `begin` claims the key; the first caller runs the action and calls `complete` with the result
    (or `fail` to free the key so a retry can run). A repeat with the same body gets the stored result and nothing
    runs again; the same key with another body, or while the first is still running, is a ConflictException (409).
    Keys are kept per tenant (platform actions under one fixed platform namespace) and expire after 24 hours.
    @dependencies IdempotencyKeyRepository, ClockService, ConflictException
    Class RTM: US-SEC01-010 | ST-SEC01-010-BE-01 | no contract | A04 AC-SEC-PLT-20
    """

    def __init__(self, repository: IdempotencyKeyRepository, clock: ClockService | None = None) -> None:
        self._repo = repository
        self._clock = clock or ClockService()

    async def begin(self, scope: TenantScope, key: str, request_hash: str) -> IdempotencyOutcome:
        """
        @method IdempotencyService.begin
        @story US-SEC01-010
        Step 1: insert the key as in progress. Step 2: if it was there already, same body and finished gives the stored
        result; another body or still running gives a conflict. A row that has expired is dropped and the key taken again.
        """
        if not isinstance(scope, TenantScope):
            raise ValueError("a tenant scope is required")
        if not isinstance(key, str) or not KEY_PATTERN.match(key):
            raise InvalidRequestException([("Idempotency-Key", "format")])
        if not isinstance(request_hash, str) or not HASH_PATTERN.match(request_hash):
            raise ValueError("the request hash must be 64 hex characters")
        tenant = uuid.UUID(scope.tenant_id) if scope.tenant_id else PLATFORM_NAMESPACE
        record = IdempotencyRecord(tenant, key, request_hash)
        for _ in range(3):
            now = self._clock.now_utc()
            if await self._repo.insert_if_absent(tenant, key, request_hash, now + timedelta(hours=TTL_HOURS)):
                return IdempotencyOutcome(True, record)
            row = await self._repo.get(tenant, key)
            if row is None:
                continue  # it went away between the two calls: take it again
            if row.expires_at <= now:
                await self._repo.purge_expired(now)
                continue
            if not hmac.compare_digest(row.request_hash, request_hash) or row.status != DONE:
                raise ConflictException()
            return IdempotencyOutcome(False, record, dict(row.response_json or {}))
        raise ConflictException()

    async def complete(self, record: IdempotencyRecord, response: dict[str, Any]) -> bool:
        """
        @method IdempotencyService.complete
        @story US-SEC01-010
        Keeps the result of the first run (a JSON object up to 64 KiB). False when the key is not in progress any more.
        """
        if not isinstance(response, dict) or len(json.dumps(response, default=str)) > MAX_RESPONSE_BYTES:
            raise ValueError("the response must be a JSON object up to 64 KiB")
        return await self._repo.finish(record.tenant_id, record.key, response)

    async def fail(self, record: IdempotencyRecord) -> bool:
        """
        @method IdempotencyService.fail
        @story US-SEC01-010
        Frees the key after a failed run so a retry can run; a finished key is kept.
        """
        return await self._repo.release(record.tenant_id, record.key)

    async def purge(self) -> int:
        """
        @method IdempotencyService.purge
        @story US-SEC01-010
        Removes the keys that expired (24 hours); called by the scheduler.
        """
        return await self._repo.purge_expired(self._clock.now_utc())
