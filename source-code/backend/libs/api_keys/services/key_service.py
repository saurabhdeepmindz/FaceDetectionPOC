"""
@file     libs/api_keys/services/key_service.py
@module   Session and credentials
@description
  Creates and revokes API keys of a tenant. The whole key is returned once and only its SHA-256 is stored; a revoked key leaves the cache at once; both actions are audited without the secret.
  In plain words: the secret is shown once and never kept; revoking works at once on this node.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/api_keys/services/key_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-013, US-SEC01-009
@subtask  ST-SEC01-013-BE-03
@owasp   A02 AC-SEC-PLT-07
"""

import hashlib
import re
import uuid
from collections.abc import Iterable

from libs.api_keys.models.api_key_model import ACTIVE, REVOKED, ApiKeyModel
from libs.api_keys.policies.key_status_policy import KeyStatusPolicy
from libs.api_keys.repositories.api_key import ApiKeyRepository
from libs.audit import AuditAction
from libs.cache import KeyCacheService
from libs.common import (
    ClockService,
    ForbiddenException,
    InvalidRequestException,
    Principal,
    SecureTokenService,
)

KEY_PREFIX = "fdk_"
SCOPE_FORM = re.compile(r"[a-z][a-z0-9_.:-]{0,63}\Z", re.ASCII)
MAX_SCOPES = 20
MAX_LABEL = 100


class KeyService:
    """
    @class KeyService
    @story US-SEC01-013, US-SEC01-009
    @subtask ST-SEC01-013-BE-03
    @owasp A02 AC-SEC-PLT-07
    In plain words: `create` returns the whole key once (`fdk_<id>.<32-byte secret>`) and stores only its SHA-256;
    `revoke` checks the status table, saves, drops the cache entry and writes the audit entry.
    @dependencies ApiKeyRepository, KeyStatusPolicy, KeyCacheService, AuditService, SecureTokenService
    Class RTM: US-SEC01-013, US-SEC01-009 | ST-SEC01-013-BE-03 | no contract | A02 AC-SEC-PLT-07
    """

    def __init__(self, repo: ApiKeyRepository, status: KeyStatusPolicy, cache: KeyCacheService, audit, tokens: SecureTokenService,
                 clock: ClockService) -> None:
        self._repo, self._status, self._cache, self._audit, self._tokens, self._clock = repo, status, cache, audit, tokens, clock

    async def create(self, actor: Principal, label: str | None, key_scope: Iterable[str]) -> dict:
        """
        @method KeyService.create
        @story US-SEC01-013, US-SEC01-009
        Makes a key for the actor's tenant. Returns `{"key_id", "key", "label", "scopes"}`; `key` is the only copy.
        """
        tenant = self._tenant(actor)
        scopes = self._scopes(key_scope)
        if label is not None and (not isinstance(label, str) or not label.strip() or len(label) > MAX_LABEL):
            raise InvalidRequestException([("label", "invalid")])
        key_id = KEY_PREFIX + self._tokens.new_token(16)
        raw = f"{key_id}.{self._tokens.new_token(32)}"
        row = ApiKeyModel(tenant_id=tenant, key_id=key_id, key_hash=hashlib.sha256(raw.encode("utf-8")).hexdigest(),
                          label=label, scopes=scopes, status=ACTIVE)
        await self._repo.insert(row)
        await self._record(actor, AuditAction.KEY_CREATE, key_id, {"label": label, "scopes": scopes})
        return {"key_id": key_id, "key": raw, "label": label, "scopes": scopes}

    async def revoke(self, actor: Principal, key_id: str) -> None:
        """
        @method KeyService.revoke
        @story US-SEC01-013, US-SEC01-009
        Revokes a key of the actor's tenant. An unknown key and another tenant's key give the same refusal; a key that is
        already revoked is a conflict. The cache entry is dropped after the save.
        """
        tenant = self._tenant(actor)
        row = await self._repo.get_by_key_id(key_id) if isinstance(key_id, str) else None
        if row is None or row.tenant_id != tenant:
            raise ForbiddenException("key_unknown")
        self._status.assert_allowed(row.status, REVOKED)
        await self._repo.set_status(tenant, key_id, REVOKED, self._clock.now_utc())
        self._cache.evict(key_id)
        await self._record(actor, AuditAction.KEY_REVOKE, key_id, {})

    @staticmethod
    def _tenant(actor: Principal) -> uuid.UUID:
        try:
            return uuid.UUID(str(actor.tenant_id))
        except ValueError:
            raise ForbiddenException("no_tenant") from None

    @staticmethod
    def _scopes(values: Iterable[str]) -> list[str]:
        scopes = list(values)
        if len(scopes) > MAX_SCOPES or any(not isinstance(s, str) or SCOPE_FORM.match(s) is None for s in scopes):
            raise InvalidRequestException([("scopes", "invalid")])
        return sorted(set(scopes))

    async def _record(self, actor: Principal, action: AuditAction, key_id: str, details: dict) -> None:
        await self._audit.record(actor=actor.subject_id, action=action, target=key_id, result="success",
                                 tenant_id=uuid.UUID(str(actor.tenant_id)), details=details)
