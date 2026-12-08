"""
@file     libs/reports/ports/report_storage_port.py
@module   Error handling
@description
  Report job, status and failure.
  In plain words: Report job, status and failure. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/libs/reports/ports/report_storage_port.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-007
@subtask  ST-API06-007-BE-06
@contract C-API06-07
"""

class ReportStoragePort:
    """
    @class ReportStoragePort
    @story US-API06-007
    @subtask ST-API06-007-BE-06
    @contract C-API06-07
    In plain words: Report job, status and failure.
    @dependencies none
    Class RTM: US-API06-007 | ST-API06-007-BE-06 | C-API06-07
    """

    def put(self):
        """
        @method ReportStoragePort.put
        @story US-API06-007
        """
        # TODO: steps of ReportStoragePort.put as the LLD slice describes them
        raise NotImplementedError

    def signed_url(self):
        """
        @method ReportStoragePort.signed_url
        @story US-API06-007
        """
        # TODO: steps of ReportStoragePort.signed_url as the LLD slice describes them
        raise NotImplementedError

    def delete_older_than(self):
        """
        @method ReportStoragePort.delete_older_than
        @story US-API06-007
        """
        # TODO: steps of ReportStoragePort.delete_older_than as the LLD slice describes them
        raise NotImplementedError

