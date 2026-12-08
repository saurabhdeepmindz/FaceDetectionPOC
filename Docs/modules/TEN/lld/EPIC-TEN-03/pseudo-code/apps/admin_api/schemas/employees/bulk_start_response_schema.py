"""
@file     apps/admin_api/schemas/employees/bulk_start_response_schema.py
@module   Session and credentials
@description
  Tenant Admin starts a bulk upload of photos and a list (server).
  In plain words: Tenant Admin starts a bulk upload of photos and a list (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@lld-file docs/modules/TEN/lld/EPIC-TEN-03/LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-03/pseudo-code/apps/admin_api/schemas/employees/bulk_start_response_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN03-003
@subtask  ST-TEN03-003-BE-04
@contract C-TEN03-03
"""

class BulkStartResponse:
    """
    @class BulkStartResponse
    @story US-TEN03-003
    @subtask ST-TEN03-003-BE-04
    @contract C-TEN03-03
    In plain words: Tenant Admin starts a bulk upload of photos and a list (server).
    @dependencies none
    Class RTM: US-TEN03-003 | ST-TEN03-003-BE-04 | C-TEN03-03
    """

    def job_id(self):
        """
        @method BulkStartResponse.job_id
        @story US-TEN03-003
        """
        # TODO: steps of BulkStartResponse.job_id as the LLD slice describes them
        raise NotImplementedError

    def rows_accepted(self):
        """
        @method BulkStartResponse.rows_accepted
        @story US-TEN03-003
        """
        # TODO: steps of BulkStartResponse.rows_accepted as the LLD slice describes them
        raise NotImplementedError

