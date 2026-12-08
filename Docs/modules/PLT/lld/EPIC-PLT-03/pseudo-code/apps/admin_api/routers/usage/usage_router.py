"""
@file     apps/admin_api/routers/usage/usage_router.py
@module   Session and credentials
@description
  Platform administrator: usage per tenant for a period, by outcome.
  In plain words: Platform administrator: usage per tenant for a period, by outcome. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@lld-file docs/modules/PLT/lld/EPIC-PLT-03/LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-03/pseudo-code/apps/admin_api/routers/usage/usage_router.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT03-003
@subtask  ST-PLT03-003-BE-12
@contract C-PLT03-01
"""

class usage_router:
    """
    @class usage_router
    @story US-PLT03-003
    @subtask ST-PLT03-003-BE-12
    @contract C-PLT03-01
    @owasp A01 AC-SEC-PLT-07-01
    @owasp A01 AC-SEC-PLT-07-07
    @owasp A05 AC-SEC-PLT-07-08
    In plain words: Platform administrator: usage per tenant for a period, by outcome.
    @dependencies none
    Class RTM: US-PLT03-003 | ST-PLT03-003-BE-12 | C-PLT03-01 | A01 AC-SEC-PLT-07-01; A01 AC-SEC-PLT-07-07; A05 AC-SEC-PLT-07-08
    """

    def get_usage(self):
        """
        @method usage_router.get_usage
        @story US-PLT03-003
        """
        # TODO: Same refusal on the platform usage route and the CSV; tenant credentials get nothing
        raise NotImplementedError

