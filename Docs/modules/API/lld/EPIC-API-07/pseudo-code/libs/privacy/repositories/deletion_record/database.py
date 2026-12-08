"""
@file     libs/privacy/repositories/deletion_record/database.py
@module   Session and credentials
@description
  DatabaseDeletionRecordRepository add. The only code that touches deletion_records; tenant filter from TenantScopeService.
  In plain words: DatabaseDeletionRecordRepository add. The only code that touches deletion_records; tenant filter from TenantScopeService. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/libs/privacy/repositories/deletion_record/database.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-003
@subtask  ST-API07-003-BE-09
@contract C-API07-03
"""

class DatabaseDeletionRecordRepository:
    """
    @class DatabaseDeletionRecordRepository
    @story US-API07-003
    @subtask ST-API07-003-BE-09
    @contract C-API07-03
    @owasp A02 AC-SEC-API-07-10
    In plain words: DatabaseDeletionRecordRepository add. The only code that touches deletion_records; tenant filter from TenantScopeService.
    @dependencies none
    Class RTM: US-API07-003 | ST-API07-003-BE-09 | C-API07-03 | A02 AC-SEC-API-07-10
    """

    def run(self):
        """
        @method DatabaseDeletionRecordRepository.run
        @story US-API07-003
        """
        # TODO: The deletion record holds only id, requester, time and scope
        raise NotImplementedError

