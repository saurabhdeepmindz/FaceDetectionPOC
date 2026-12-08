"""
@file     libs/api_keys/services/key_service.py
@module   Session and credentials
@description
  returns the secret once;  (status table, cache evict, audit).
  In plain words: returns the secret once;  (status table, cache evict, audit). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/api_keys/services/key_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-013, US-SEC01-009
@subtask  ST-SEC01-013-BE-03
"""

class KeyService:
    """
    @class KeyService
    @story US-SEC01-013, US-SEC01-009
    @subtask ST-SEC01-013-BE-03
    @owasp A02 AC-SEC-PLT-07
    In plain words: returns the secret once;  (status table, cache evict, audit).
    @dependencies ApiKeyRepository.insert, AuditService.record, KeyCacheService.evict, KeyStatusPolicy.assert_allowed, SecureTokenService.new_token
    Class RTM: US-SEC01-013, US-SEC01-009 | ST-SEC01-013-BE-03 | no contract | A02 AC-SEC-PLT-07
    """

    def create(self, scope, label, key_scope):
        """
        @method KeyService.create
        @story US-SEC01-013, US-SEC01-009
        """
        # TODO: step 1: Build `key_id` and a 32-byte secret (uses `SecureTokenService.new_token`)
        # TODO: step 2: Store only the SHA-256 of the full key; the full key is returned once to the caller (uses `ApiKeyRepository.insert`)
        # TODO: step 3: Audit entry `KEY_CREATED` (no secret in it) (uses `AuditService.record`)
        raise NotImplementedError

    def revoke(self, actor, key_id):
        """
        @method KeyService.revoke
        @story US-SEC01-013, US-SEC01-009
        """
        # TODO: step 1: Check `active` to `revoked` in the status table (uses `KeyStatusPolicy.assert_allowed`)
        # TODO: step 2: Save, then evict the cache entry at once (a revoked key is refused within 60 seconds at most, at once on this node) (uses `KeyCacheService.evict`)
        # TODO: step 3: Audit entry `KEY_REVOKED` (uses `AuditService.record`)
        raise NotImplementedError

