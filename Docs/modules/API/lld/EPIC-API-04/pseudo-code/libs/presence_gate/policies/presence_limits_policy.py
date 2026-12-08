"""
@file     libs/presence_gate/policies/presence_limits_policy.py
@module   Session and credentials
@description
  Gate limits per group, with standard values when none are set.
  In plain words: Gate limits per group, with standard values when none are set. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/policies/presence_limits_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API04-003
@subtask  ST-API04-003-BE-02
@contract C-API04-03
"""

class PresenceLimitsPolicy:
    """
    @class PresenceLimitsPolicy
    @story US-API04-003
    @subtask ST-API04-003-BE-02
    @contract C-API04-03
    In plain words: Gate limits per group, with standard values when none are set.
    @dependencies none
    Class RTM: US-API04-003 | ST-API04-003-BE-02 | C-API04-03
    """

    def standard(self):
        """
        @method PresenceLimitsPolicy.standard
        @story US-API04-003
        """
        # TODO: steps of PresenceLimitsPolicy.standard as the LLD slice describes them
        raise NotImplementedError

    def resolve(self):
        """
        @method PresenceLimitsPolicy.resolve
        @story US-API04-003
        """
        # TODO: step 1: Start from `standard` (values of `PresenceGateSettings`: 18, 32, 22, 22, 20, 1.8, 80, 0.72). (uses `PresenceLimitsPolicy.standard`)
        # TODO: step 2: Apply the overrides of the group (only known field names). (uses `PresenceLimitsPolicy.standard`)
        # TODO: step 3: For `mode` enroll raise the minimum face height to at least 20 % (the larger of the override and 20). (uses `PresenceLimitsPolicy.standard`)
        # TODO: step 4: Return `GateLimits`. An override can never switch a rule off (range check is on save, slice D). (uses `PresenceLimitsPolicy.standard`)
        raise NotImplementedError

