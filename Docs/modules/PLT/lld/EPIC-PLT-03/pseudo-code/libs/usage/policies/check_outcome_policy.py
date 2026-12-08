"""
@file     libs/usage/policies/check_outcome_policy.py
@module   Access control
@description
  Platform administrator: every processed check is counted per tenant, day and month.
  In plain words: Platform administrator: every processed check is counted per tenant, day and month. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@lld-file docs/modules/PLT/lld/EPIC-PLT-03/LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-03/pseudo-code/libs/usage/policies/check_outcome_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT03-001
@subtask  ST-PLT03-001-BE-11
"""

class CheckOutcomePolicy:
    """
    @class CheckOutcomePolicy
    @story US-PLT03-001
    @subtask ST-PLT03-001-BE-11
    In plain words: Platform administrator: every processed check is counted per tenant, day and month.
    @dependencies none
    Class RTM: US-PLT03-001 | ST-PLT03-001-BE-11 | no contract
    """

    def classify(self):
        """
        @method CheckOutcomePolicy.classify
        @story US-PLT03-001
        """
        # TODO: steps of CheckOutcomePolicy.classify as the LLD slice describes them
        raise NotImplementedError

