"""
@file     libs/api_keys/services/key_verification_service.py
@module   Session and credentials
@description
  Checks a raw API key (`key_id.secret`) against the stored SHA-256 in constant time.
  In plain words: finds the key by its public part, compares hashes without timing leaks, hands back who the key is.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/api_keys/services/key_verification_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-013, US-SEC01-001
@subtask  ST-SEC01-013-BE-04
"""
import hashlib
import hmac

from libs.api_keys.ports.key_lookup_port import KeyLookupPort
from libs.common import KIND_KEY, IdentifierPolicy, Principal, UnauthorizedException

_DUMMY_HASH = hashlib.sha256(b"no-such-key").hexdigest()


class KeyVerificationService:
    """
    @class KeyVerificationService
    @story US-SEC01-013, US-SEC01-001
    @subtask ST-SEC01-013-BE-04
    @owasp A02 AC-SEC-PLT-07
    In plain words: one refusal for malformed, unknown, wrong and revoked keys; an unknown key still does a compare.
    @dependencies KeyLookupPort, IdentifierPolicy, Principal, UnauthorizedException
    Class RTM: US-SEC01-013, US-SEC01-001 | ST-SEC01-013-BE-04 | no contract | A02 AC-SEC-PLT-07
    """

    def __init__(self, lookup: KeyLookupPort, identifiers: IdentifierPolicy | None = None) -> None:
        self._lookup = lookup
        self._ids = identifiers or IdentifierPolicy()

    async def verify(self, raw_key: object) -> Principal:
        """
        @method KeyVerificationService.verify
        @story US-SEC01-013, US-SEC01-001
        Returns the key principal, or raises UnauthorizedException (same body for every reason).
        """
        key_id = self._split(raw_key)
        record = await self._lookup.find_by_key_id(key_id)
        expected = record.get("key_hash", "") if record else ""
        given = hashlib.sha256(str(raw_key).encode("utf-8")).hexdigest()
        same = hmac.compare_digest(given, expected or _DUMMY_HASH)
        if record is None or not same or record.get("status") != "active":
            raise UnauthorizedException("key refused")
        return Principal(kind=KIND_KEY, subject_id=key_id, tenant_id=record.get("tenant_id"),
                         scopes=frozenset(record.get("scopes") or ()))

    def _split(self, raw_key: object) -> str:
        if not isinstance(raw_key, str) or raw_key.count(".") != 1:
            raise UnauthorizedException("key malformed")
        key_id, secret = raw_key.split(".")
        if not secret or not self._ids.is_valid(key_id):
            raise UnauthorizedException("key malformed")
        return key_id
