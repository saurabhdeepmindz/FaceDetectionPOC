"""
@file     apps/recognition_api/dependencies/idempotency_dependency.py
@module   Error handling
@description
  Idempotency-Key and paging on list calls.
  In plain words: Idempotency-Key and paging on list calls. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-05/pseudo-code/apps/recognition_api/dependencies/idempotency_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-API05-006
@subtask  ST-API05-006-BE-01
@contract C-API05-06
"""

class IdempotencyDependency:
    """
    @class IdempotencyDependency
    @story US-API05-006
    @subtask ST-API05-006-BE-01
    @contract C-API05-06
    In plain words: Idempotency-Key and paging on list calls.
    @dependencies SafeHeaderService.clean_idempotency_key
    Class RTM: US-API05-006 | ST-API05-006-BE-01 | C-API05-06
    """

    def __call__(self):
        """
        @method IdempotencyDependency.__call__
        @story US-API05-006
        """
        # TODO: step 1: Read `Idempotency-Key` through `SafeHeaderService.clean_idempotency_key`. (uses `SafeHeaderService.clean_idempotency_key`, repeat-protection helper (EPIC-SEC-01))
        # TODO: step 2: Call the platform repeat-protection helper `begin(tenant, route, key)`: a first call returns a token and the route runs; a repeat returns the stored result of the first call and creates nothing new (AC-API-05-12). (uses `SafeHeaderService.clean_idempotency_key`, repeat-protection helper (EPIC-SEC-01))
        # TODO: step 3: A repeat that arrives while the first is still running waits for it (no second effect). (uses `SafeHeaderService.clean_idempotency_key`, repeat-protection helper (EPIC-SEC-01))
        raise NotImplementedError

    def store_result(self):
        """
        @method IdempotencyDependency.store_result
        @story US-API05-006
        """
        # TODO: step 1: After a good first call store status and body in the marker (24 hours). The body is the envelope, which holds no template or image.
        raise NotImplementedError

