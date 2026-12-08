"""
@file     libs/database/services/idempotency_service.py
@module   Input handling
@description
  Input handling: repeat has no second effect; failed multi-step actions are undone.
  In plain words: Input handling: repeat has no second effect; failed multi-step actions are undone. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/database/services/idempotency_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-010
@subtask  ST-SEC01-010-BE-01
"""

class IdempotencyService:
    """
    @class IdempotencyService
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-01
    @owasp A04 AC-SEC-PLT-20
    In plain words: Input handling: repeat has no second effect; failed multi-step actions are undone.
    @dependencies IdempotencyKeyRepository.get, IdempotencyKeyRepository.insert_if_absent, purge_expired
    Class RTM: US-SEC01-010 | ST-SEC01-010-BE-01 | no contract | A04 AC-SEC-PLT-20
    """

    def begin(self, scope, key, request_hash):
        """
        @method IdempotencyService.begin
        @story US-SEC01-010
        """
        # TODO: step 1: Insert `(tenant, key, request_hash)` if absent (`in_progress`) (uses `IdempotencyKeyRepository.insert_if_absent`)
        # TODO: step 2: Same key and same body: return the stored first result; same key with another body: `ConflictException`; still in progress: `ConflictException` (uses `IdempotencyKeyRepository.get`)
        # TODO: step 3: `complete` stores the response; `fail` frees the key so a retry can run; rows expire after 24 hours (uses `purge_expired`)
        raise NotImplementedError

    def complete(self, record, response):
        """
        @method IdempotencyService.complete
        @story US-SEC01-010
        """
        # TODO: A repeated action has no second effect (idempotency key)
        raise NotImplementedError

    def fail(self, record):
        """
        @method IdempotencyService.fail
        @story US-SEC01-010
        """
        # TODO: A repeated action has no second effect (idempotency key)
        raise NotImplementedError

