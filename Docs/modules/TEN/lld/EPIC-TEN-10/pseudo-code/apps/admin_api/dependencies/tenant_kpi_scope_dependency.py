"""
@file     apps/admin_api/dependencies/tenant_kpi_scope_dependency.py
@module   Access control
@description
  tenant_kpi_scope_dependency require_kpi_reader [security].
  In plain words: tenant_kpi_scope_dependency require_kpi_reader [security]. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@lld-file docs/modules/TEN/lld/EPIC-TEN-10/LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-10/pseudo-code/apps/admin_api/dependencies/tenant_kpi_scope_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN10-001
@subtask  ST-TEN10-001-BE-03
@contract C-TEN10-01
"""

class tenant_kpi_scope_dependency:
    """
    @class tenant_kpi_scope_dependency
    @story US-TEN10-001
    @subtask ST-TEN10-001-BE-03
    @contract C-TEN10-01
    @owasp A01 AC-SEC-TEN-17-01
    @owasp A01 AC-SEC-TEN-17-04
    In plain words: tenant_kpi_scope_dependency require_kpi_reader [security].
    @dependencies none
    Class RTM: US-TEN10-001 | ST-TEN10-001-BE-03 | C-TEN10-01 | A01 AC-SEC-TEN-17-01; A01 AC-SEC-TEN-17-04
    """

    def run(self):
        """
        @method tenant_kpi_scope_dependency.run
        @story US-TEN10-001
        """
        # TODO: A user of tenant A cannot read tenant B: the tenant comes from the session; another tenant's gate is refused
        raise NotImplementedError

