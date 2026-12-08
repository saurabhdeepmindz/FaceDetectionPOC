"""
@file     libs/reports/services/csv_writer_service.py
@module   Security test set
@description
  Download a report file safely.
  In plain words: Download a report file safely. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/libs/reports/services/csv_writer_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-008
@subtask  ST-API06-008-BE-02
@contract C-API06-08
"""

class CsvWriterService:
    """
    @class CsvWriterService
    @story US-API06-008
    @subtask ST-API06-008-BE-02
    @contract C-API06-08
    In plain words: Download a report file safely.
    @dependencies CsvCellPolicy.neutralise
    Class RTM: US-API06-008 | ST-API06-008-BE-02 | C-API06-08
    """

    def write(self):
        """
        @method CsvWriterService.write
        @story US-API06-008
        """
        # TODO: step 1: Write the header and the rows; run each text cell through `CsvCellPolicy.neutralise`; quote per RFC 4180; no image, template, key or password is ever a column. (uses `CsvCellPolicy.neutralise`)
        raise NotImplementedError

