"""
@file     apps/admin_api/schemas/monitoring/kpis_query_schema.py
@module   Session and credentials
@description
  Tenant user: figures of the dashboard tiles for a period and gate.
  In plain words: Tenant user: figures of the dashboard tiles for a period and gate. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@lld-file docs/modules/TEN/lld/EPIC-TEN-01/LLD-EPIC-TEN-01-tenant-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-01/pseudo-code/apps/admin_api/schemas/monitoring/kpis_query_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN01-003
@subtask  ST-TEN01-003-BE-08
@contract C-TEN01-03
"""

class KpisQuerySchema:
    """
    @class KpisQuerySchema
    @story US-TEN01-003
    @subtask ST-TEN01-003-BE-08
    @contract C-TEN01-03
    @owasp A03 AC-SEC-TEN-03-04
    In plain words: Tenant user: figures of the dashboard tiles for a period and gate.
    @dependencies none
    Class RTM: US-TEN01-003 | ST-TEN01-003-BE-08 | C-TEN01-03 | A03 AC-SEC-TEN-03-04
    """

    def validate_filters(self):
        """
        @method KpisQuerySchema.validate_filters
        @story US-TEN01-003
        """
        # TODO: Wrong period, gate, step or range refused naming the field; no data returned
        raise NotImplementedError

