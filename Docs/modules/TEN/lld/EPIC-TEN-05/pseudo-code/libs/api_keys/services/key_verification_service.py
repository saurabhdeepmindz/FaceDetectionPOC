"""
@file     libs/api_keys/services/key_verification_service.py
@module   Audit and logging
@description
  Check a presented key: hash, scope, cache, last used, refusals.
  In plain words: Check a presented key: hash, scope, cache, last used, refusals. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@lld-file docs/modules/TEN/lld/EPIC-TEN-05/LLD-EPIC-TEN-05-api-keys-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-05/pseudo-code/libs/api_keys/services/key_verification_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN05-004
@subtask  ST-TEN05-004-BE-07
@contract C-TEN05-07
"""

class KeyVerificationService:
    """
    @class KeyVerificationService
    @story US-TEN05-004
    @subtask ST-TEN05-004-BE-07
    @contract C-TEN05-07
    @owasp A01 AC-SEC-TEN-12-04
    In plain words: Check a presented key: hash, scope, cache, last used, refusals.
    @dependencies DatabaseApiKeyRepository.find_by_key_id, KeyCacheService.get, KeyCacheService.put, KeyFormatPolicy.split, KeyRefusalMonitorService.count_refusal, KeyRefusedException, KeySecretService.hash_secret, KeySecretService.matches, LastUsedService.touch, PresentedKeyService.parse, TenantStatePort.is_active, required_scope
    Class RTM: US-TEN05-004 | ST-TEN05-004-BE-07 | C-TEN05-07 | A01 AC-SEC-TEN-12-04
    """

    def verify(self):
        """
        @method KeyVerificationService.verify
        @story US-TEN05-004
        """
        # TODO: step 1: Take the presented key from the header; a key found in the address or query text is refused (uses `PresentedKeyService.parse`)
        # TODO: step 2: Split into key id and secret; hash the presented key (uses `KeyFormatPolicy.split`, `KeySecretService.hash_secret`)
        # TODO: step 3: Look in the cache by key id; on a miss read the table by key id and fill the cache (60 seconds) (uses `KeyCacheService.get`, `DatabaseApiKeyRepository.find_by_key_id`, `KeyCacheService.put`)
        # TODO: step 4: Compare the hashes in constant time; refuse if they differ, the key is Revoked, the key is unknown or the tenant is suspended, always with the same result (uses `KeySecretService.matches`, `TenantStatePort.is_active`, `KeyRefusedException`)
        # TODO: step 5: Check the scope against the route group the caller names (`device` or `admin`) (uses `required_scope` parameter)
        # TODO: step 6: Update last used at most once a minute; the call is not delayed by it (uses `LastUsedService.touch`)
        # TODO: step 7: On any refusal count it toward the alert; return `VerifiedKey` (tenant, scope, limit) on success (uses `KeyRefusalMonitorService.count_refusal`)
        raise NotImplementedError

    def _from_cache(self):
        """
        @method KeyVerificationService._from_cache
        @story US-TEN05-004
        """
        # TODO: No valid session or key: refused with the standard error; the same answer for an unknown, a revoked and a wrong key
        raise NotImplementedError

    def _from_database(self):
        """
        @method KeyVerificationService._from_database
        @story US-TEN05-004
        """
        # TODO: No valid session or key: refused with the standard error; the same answer for an unknown, a revoked and a wrong key
        raise NotImplementedError

    def _refuse(self):
        """
        @method KeyVerificationService._refuse
        @story US-TEN05-004
        """
        # TODO: No valid session or key: refused with the standard error; the same answer for an unknown, a revoked and a wrong key
        raise NotImplementedError

