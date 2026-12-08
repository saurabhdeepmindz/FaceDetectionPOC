"""
@file     apps/recognition_api/routers/telemetry/summary_router.py
@module   Input handling
@description
  Integrator developer reads the summary figures of the tenant.
  In plain words: Integrator developer reads the summary figures of the tenant. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@lld-file docs/modules/TEN/lld/EPIC-TEN-01/LLD-EPIC-TEN-01-tenant-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-01/pseudo-code/apps/recognition_api/routers/telemetry/summary_router.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN01-001
@subtask  ST-TEN01-001-BE-10
@contract C-TEN01-01
"""

class summary_router:
    """
    @class summary_router
    @story US-TEN01-001
    @subtask ST-TEN01-001-BE-10
    @contract C-TEN01-01
    @owasp A07 AC-SEC-TEN-03-02
    In plain words: Integrator developer reads the summary figures of the tenant.
    @dependencies none
    Class RTM: US-TEN01-001 | ST-TEN01-001-BE-10 | C-TEN01-01 | A07 AC-SEC-TEN-03-02
    """

    def get_summary(self):
        """
        @method summary_router.get_summary
        @story US-TEN01-001
        """
        # TODO: A revoked or missing key is 401 on the integrator calls
        raise NotImplementedError

