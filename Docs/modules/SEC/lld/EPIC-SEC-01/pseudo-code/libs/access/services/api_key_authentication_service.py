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
@status   pseudo
@story    US-SEC01-001
@subtask  ST-SEC01-001-BE-03
"""

class ApiKeyAuthenticationService:
    """
    @class ApiKeyAuthenticationService
    @story US-SEC01-001
    @subtask ST-SEC01-001-BE-03
    In plain words: Access control: guards on every route, public list and refuse when a check fails.
    @dependencies IdentifierPolicy.is_valid, KeyCacheService.get, KeyStatusPolicy, KeyVerificationService.verify, Principal
    Class RTM: US-SEC01-001 | ST-SEC01-001-BE-03 | no contract
    """

    def authenticate(self, raw_key):
        """
        @method ApiKeyAuthenticationService.authenticate
        @story US-SEC01-001
        """
        # TODO: step 1: Split `key_id.secret`; a malformed value gives the same refusal as a wrong key (uses `IdentifierPolicy.is_valid`)
        # TODO: step 2: Read the cached identity (60 seconds); on a miss call the verifier (uses `KeyCacheService.get`, `KeyVerificationService.verify`)
        # TODO: step 3: Compare the SHA-256 of the full key in constant time; an unknown `key_id` still does a dummy compare (uses `KeyVerificationService.verify`)
        # TODO: step 4: Refuse a revoked key (cache evicted at once on revoke) (uses `KeyStatusPolicy`)
        # TODO: step 5: Return `Principal(kind=key, tenant_id, scope)`; the tenant is the key's tenant (uses `Principal`)
        raise NotImplementedError

