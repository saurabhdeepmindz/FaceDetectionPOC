"""
@file     libs/usage/policies/usage_period_policy.py
@module   Session and credentials
@description
  Platform administrator: usage per tenant for a period, by outcome.
  In plain words: Platform administrator: usage per tenant for a period, by outcome. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@lld-file docs/modules/PLT/lld/EPIC-PLT-03/LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-03/pseudo-code/libs/usage/policies/usage_period_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT03-003
@subtask  ST-PLT03-003-BE-05
@contract C-PLT03-01
"""

class UsagePeriodPolicy:
    """
    @class UsagePeriodPolicy
    @story US-PLT03-003
    @subtask ST-PLT03-003-BE-05
    @contract C-PLT03-01
    @owasp A04 AC-SEC-PLT-07-05
    In plain words: Platform administrator: usage per tenant for a period, by outcome.
    @dependencies none
    Class RTM: US-PLT03-003 | ST-PLT03-003-BE-05 | C-PLT03-01 | A04 AC-SEC-PLT-07-05
    """

    def check(self):
        """
        @method UsagePeriodPolicy.check
        @story US-PLT03-003
        """
        # TODO: Period over 24 months refused; repeated exports limited with 429 and Retry-After
        raise NotImplementedError

