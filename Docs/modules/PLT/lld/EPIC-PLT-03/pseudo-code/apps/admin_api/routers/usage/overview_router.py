"""
@file     apps/admin_api/routers/usage/overview_router.py
@module   Configuration and delivery
@description
  Platform administrator: figures for the platform overview.
  In plain words: Platform administrator: figures for the platform overview. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@lld-file docs/modules/PLT/lld/EPIC-PLT-03/LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-03/pseudo-code/apps/admin_api/routers/usage/overview_router.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT03-005
@subtask  ST-PLT03-005-BE-05
@contract C-PLT03-03
"""

class overview_router:
    """
    @class overview_router
    @story US-PLT03-005
    @subtask ST-PLT03-005-BE-05
    @contract C-PLT03-03
    @owasp A01 AC-SEC-PLT-02-01
    @owasp A09 AC-SEC-PLT-02-01
    In plain words: Platform administrator: figures for the platform overview.
    @dependencies none
    Class RTM: US-PLT03-005 | ST-PLT03-005-BE-05 | C-PLT03-03 | A01 AC-SEC-PLT-02-01; A09 AC-SEC-PLT-02-01
    """

    def get_overview(self):
        """
        @method overview_router.get_overview
        @story US-PLT03-005
        """
        # TODO: Platform routes refuse tenant roles, tenant viewers and no session; tenant never taken from the request
        raise NotImplementedError

