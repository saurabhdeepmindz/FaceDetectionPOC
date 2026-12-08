"""
@file     libs/queues/ports/bulk_enrol_job_port.py
@module   Session and credentials
@description
  JobNames add J4 bulk_enrol.
  In plain words: JobNames add J4 bulk_enrol. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@lld-file docs/modules/TEN/lld/EPIC-TEN-03/LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-03/pseudo-code/libs/queues/ports/bulk_enrol_job_port.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN03-003
@subtask  ST-TEN03-003-BE-14
@contract C-TEN03-03
"""

class BulkEnrolJob:
    """
    @class BulkEnrolJob
    @story US-TEN03-003
    @subtask ST-TEN03-003-BE-14
    @contract C-TEN03-03
    In plain words: JobNames add J4 bulk_enrol.
    @dependencies none
    Class RTM: US-TEN03-003 | ST-TEN03-003-BE-14 | C-TEN03-03
    """

    def job_id(self):
        """
        @method BulkEnrolJob.job_id
        @story US-TEN03-003
        """
        # TODO: steps of BulkEnrolJob.job_id as the LLD slice describes them
        raise NotImplementedError

    def tenant_id(self):
        """
        @method BulkEnrolJob.tenant_id
        @story US-TEN03-003
        """
        # TODO: steps of BulkEnrolJob.tenant_id as the LLD slice describes them
        raise NotImplementedError

    def row_count(self):
        """
        @method BulkEnrolJob.row_count
        @story US-TEN03-003
        """
        # TODO: steps of BulkEnrolJob.row_count as the LLD slice describes them
        raise NotImplementedError

