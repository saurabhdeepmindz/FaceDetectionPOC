"""
@file     libs/reports/repositories/report_job/contract.py
@module   Configuration and delivery
@description
  Request a report.
  In plain words: Request a report. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/libs/reports/repositories/report_job/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-006
@subtask  ST-API06-006-BE-06
@contract C-API06-06
"""

class ReportJobRepository:
    """
    @class ReportJobRepository
    @story US-API06-006
    @subtask ST-API06-006-BE-06
    @contract C-API06-06
    In plain words: Request a report.
    @dependencies none
    Class RTM: US-API06-006 | ST-API06-006-BE-06 | C-API06-06
    """

    def add(self):
        """
        @method ReportJobRepository.add
        @story US-API06-006
        """
        # TODO: steps of ReportJobRepository.add as the LLD slice describes them
        raise NotImplementedError

    def get(self):
        """
        @method ReportJobRepository.get
        @story US-API06-006
        """
        # TODO: steps of ReportJobRepository.get as the LLD slice describes them
        raise NotImplementedError

    def find_by_idempotency(self):
        """
        @method ReportJobRepository.find_by_idempotency
        @story US-API06-006
        """
        # TODO: steps of ReportJobRepository.find_by_idempotency as the LLD slice describes them
        raise NotImplementedError

    def mark(self):
        """
        @method ReportJobRepository.mark
        @story US-API06-006
        """
        # TODO: steps of ReportJobRepository.mark as the LLD slice describes them
        raise NotImplementedError

