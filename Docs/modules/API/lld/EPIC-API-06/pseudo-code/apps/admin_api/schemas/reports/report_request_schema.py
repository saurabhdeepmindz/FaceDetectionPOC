"""
@file     apps/admin_api/schemas/reports/report_request_schema.py
@module   Configuration and delivery
@description
  Request a report.
  In plain words: Request a report. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/apps/admin_api/schemas/reports/report_request_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-006
@subtask  ST-API06-006-BE-12
@contract C-API06-06
"""

class ReportRequestSchema:
    """
    @class ReportRequestSchema
    @story US-API06-006
    @subtask ST-API06-006-BE-12
    @contract C-API06-06
    @owasp A03 AC-SEC-API-06-11
    In plain words: Request a report.
    @dependencies none
    Class RTM: US-API06-006 | ST-API06-006-BE-12 | C-API06-06 | A03 AC-SEC-API-06-11
    """

    def check_lists(self):
        """
        @method ReportRequestSchema.check_lists
        @story US-API06-006
        """
        # TODO: step 1: Control (A03, AC-SEC-API-06-11): `type` must be one of `ReportType` (checks, refusals_by_reason, usage); `format` must be `csv` (Appendix B 3); `from` and `to` are dates; `group_id` is optional and checked against the tenant's groups; any other name or hostile string gives 400 naming the field and creates no job.
        raise NotImplementedError

