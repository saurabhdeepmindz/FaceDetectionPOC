"""
@file     apps/admin_api/routers/monitoring/kpi_write_refusal_router.py
@module   Access control
@description
  kpi_write_refusal_router refuse_write (POST, PUT, PATCH, DELETE on /kpis/* answer the guard, then 405) [security].
  In plain words: kpi_write_refusal_router refuse_write (POST, PUT, PATCH, DELETE on /kpis/* answer the guard, then 405) [security]. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@lld-file docs/modules/TEN/lld/EPIC-TEN-10/LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-10/pseudo-code/apps/admin_api/routers/monitoring/kpi_write_refusal_router.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN10-001
@subtask  ST-TEN10-001-BE-02
@contract C-TEN10-01
"""

class kpi_write_refusal_router:
    """
    @class kpi_write_refusal_router
    @story US-TEN10-001
    @subtask ST-TEN10-001-BE-02
    @contract C-TEN10-01
    @owasp A01 AC-SEC-TEN-17-03
    In plain words: kpi_write_refusal_router refuse_write (POST, PUT, PATCH, DELETE on /kpis/* answer the guard, then 405) [security].
    @dependencies none
    Class RTM: US-TEN10-001 | ST-TEN10-001-BE-02 | C-TEN10-01 | A01 AC-SEC-TEN-17-03
    """

    def run(self):
        """
        @method kpi_write_refusal_router.run
        @story US-TEN10-001
        """
        # TODO: A Viewer can read and export but no call stores, starts or changes a run or a target (none exists; write methods are refused)
        raise NotImplementedError

