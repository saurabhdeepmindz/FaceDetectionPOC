"""
@file     libs/access/services/api_key_authentication_service.py
@module   Access control
@description
  Access control: guards on every route, public list and refuse when a check fails.
  In plain words: Access control: guards on every route, public list and refuse when a check fails. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/access/services/api_key_authentication_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-001
@subtask  ST-SEC01-001-BE-03
"""

import hashlib
import hmac

from libs.api_keys import KeyVerificationService
from libs.cache import KeyCacheService
from libs.common import KIND_KEY, IdentifierPolicy, Principal, UnauthorizedException

ACTIVE = "active"


class ApiKeyAuthenticationService:
    """
    @class ApiKeyAuthenticationService
    @story US-SEC01-001
    @subtask ST-SEC01-001-BE-03
    In plain words: turns a raw API key into the key's Principal; every wrong key gets the same refusal.
    @dependencies IdentifierPolicy.is_valid, KeyCacheService.get, KeyStatusPolicy, KeyVerificationService.verify, Principal
    Class RTM: US-SEC01-001 | ST-SEC01-001-BE-03 | no contract
    """

    def __init__(self, verifier: KeyVerificationService, cache: KeyCacheService,
                 identifiers: IdentifierPolicy | None = None) -> None:
        self._verifier, self._cache = verifier, cache
        self._ids = identifiers or IdentifierPolicy()

    async def authenticate(self, raw_key: object) -> Principal:
        """
        @method ApiKeyAuthenticationService.authenticate
        @story US-SEC01-001
        Returns the key principal or raises UnauthorizedException (one body for every reason).
        A cache hit is still compared with the SHA-256 of the full key; a miss goes to the verifier.
        """
        key_id = self._key_id(raw_key)
        given = hashlib.sha256(str(raw_key).encode("utf-8")).hexdigest()
        cached = self._cache.get(key_id)
        if cached is not None:
            return self._from_cache(key_id, given, cached)
        principal = await self._verifier.verify(raw_key)
        self._cache.put(key_id, {"key_hash": given, "tenant_id": principal.tenant_id,
                                 "status": ACTIVE, "scopes": sorted(principal.scopes)})
        return principal

    def _key_id(self, raw_key: object) -> str:
        if not isinstance(raw_key, str) or raw_key.count(".") != 1:
            raise UnauthorizedException("key malformed")
        key_id, secret = raw_key.split(".")
        if not secret or not self._ids.is_valid(key_id):
            raise UnauthorizedException("key malformed")
        return key_id

    @staticmethod
    def _from_cache(key_id: str, given: str, cached: dict) -> Principal:
        same = hmac.compare_digest(given, str(cached.get("key_hash") or ""))
        if not same or cached.get("status") != ACTIVE or not cached.get("tenant_id"):
            raise UnauthorizedException("key refused")
        return Principal(kind=KIND_KEY, subject_id=key_id, tenant_id=cached["tenant_id"],
                         scopes=frozenset(cached.get("scopes") or ()))
