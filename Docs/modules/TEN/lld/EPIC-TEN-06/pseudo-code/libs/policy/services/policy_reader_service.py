"""
@file     libs/policy/services/policy_reader_service.py
@module   Session and credentials
@description
  Checks read the saved values (recognition, presence gate, live-person).
  In plain words: Checks read the saved values (recognition, presence gate, live-person). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@lld-file docs/modules/TEN/lld/EPIC-TEN-06/LLD-EPIC-TEN-06-match-strictness-and-policy-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-06/pseudo-code/libs/policy/services/policy_reader_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN06-013
@subtask  ST-TEN06-013-IN-03
@contract C-TEN06-05
"""

class PolicyReaderService:
    """
    @class PolicyReaderService
    @story US-TEN06-013
    @subtask ST-TEN06-013-IN-03
    @contract C-TEN06-05
    In plain words: Checks read the saved values (recognition, presence gate, live-person).
    @dependencies PolicyCacheService, PolicyValueRepository
    Class RTM: US-TEN06-013 | ST-TEN06-013-IN-03 | C-TEN06-05
    """

    def read(self):
        """
        @method PolicyReaderService.read
        @story US-TEN06-013
        """
        # TODO: step 1: 1 `PolicyCacheService.get(tenant_id)`; hit returns. 2 Miss: `PolicyValueRepository.get_by_tenant`. 3 No row: defaults of `PolicySettings`. 4 `PolicyCacheService.set` with the cache seconds. 5 Return `PolicyValues`. (uses `PolicyCacheService`, `PolicyValueRepository`)
        raise NotImplementedError

    def invalidate(self):
        """
        @method PolicyReaderService.invalidate
        @story US-TEN06-013
        """
        # TODO: step 1: 1 `PolicyCacheService.delete(tenant_id)`. Called by `PolicyService.save` after the commit. (uses `PolicyCacheService`)
        raise NotImplementedError

