"""
@file     libs/api_keys/policies/last_used_policy.py
@module   Audit and logging
@description
  Check a presented key: hash, scope, cache, last used, refusals.
  In plain words: Check a presented key: hash, scope, cache, last used, refusals. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@lld-file docs/modules/TEN/lld/EPIC-TEN-05/LLD-EPIC-TEN-05-api-keys-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-05/pseudo-code/libs/api_keys/policies/last_used_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN05-004
@subtask  ST-TEN05-004-BE-08
@contract C-TEN05-07
"""

class LastUsedPolicy:
    """
    @class LastUsedPolicy
    @story US-TEN05-004
    @subtask ST-TEN05-004-BE-08
    @contract C-TEN05-07
    In plain words: Check a presented key: hash, scope, cache, last used, refusals.
    @dependencies none
    Class RTM: US-TEN05-004 | ST-TEN05-004-BE-08 | C-TEN05-07
    """

    def is_due(self):
        """
        @method LastUsedPolicy.is_due
        @story US-TEN05-004
        """
        # TODO: steps of LastUsedPolicy.is_due as the LLD slice describes them
        raise NotImplementedError

