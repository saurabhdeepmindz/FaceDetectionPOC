"""
@file     libs/privacy/services/deletion_audit_service.py
@module   Audit and logging
@description
  _build_entry. Action face_data.delete; target is the employee id by value; no name; no template; result done; refused or failed.
  In plain words: _build_entry. Action face_data.delete; target is the employee id by value; no name; no template; result done; refused or failed. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/libs/privacy/services/deletion_audit_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-004
@subtask  ST-API07-004-BE-01
@contract C-API07-04
"""

class DeletionAuditService:
    """
    @class DeletionAuditService
    @story US-API07-004
    @subtask ST-API07-004-BE-01
    @contract C-API07-04
    @owasp A09 AC-SEC-API-07-09
    In plain words: _build_entry. Action face_data.delete; target is the employee id by value; no name; no template; result done; refused or failed.
    @dependencies none
    Class RTM: US-API07-004 | ST-API07-004-BE-01 | C-API07-04 | A09 AC-SEC-API-07-09
    """

    def record_done(self):
        """
        @method DeletionAuditService.record_done
        @story US-API07-004
        """
        # TODO: step 1: Build the entry: actor (user id or key id with type), action `face_data.delete`, target employee id, result `done`. (uses DeletionAuditService._build_entry)
        # TODO: step 2: Hand it to the audit writer; the entry is appended to the hash chain (control A09, A08). (uses AuditWriterPort.write_entry, AuditService (EPIC-SEC-01))
        # TODO: step 3: Return the entry id, or raise so that the unit of work is undone. (uses UnitOfWorkService)
        raise NotImplementedError

    def record_failed(self):
        """
        @method DeletionAuditService.record_failed
        @story US-API07-004
        """
        # TODO: Deletion, refused deletion and failed deletion each write an entry (who, what, when, result)
        raise NotImplementedError

