"""
@file     libs/privacy/services/delete_employee_data_service.py
@module   Session and credentials
@description
  _fail. Under 120 lines; each method under 30.
  In plain words: _fail. Under 120 lines; each method under 30. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/libs/privacy/services/delete_employee_data_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-003
@subtask  ST-API07-003-BE-01
@contract C-API07-03
"""

class DeleteEmployeeDataService:
    """
    @class DeleteEmployeeDataService
    @story US-API07-003
    @subtask ST-API07-003-BE-01
    @contract C-API07-03
    @owasp A04 AC-SEC-API-07-06
    @owasp A04 AC-SEC-API-07-07
    In plain words: _fail. Under 120 lines; each method under 30.
    @dependencies none
    Class RTM: US-API07-003 | ST-API07-003-BE-01 | C-API07-03 | A04 AC-SEC-API-07-06; A04 AC-SEC-API-07-07
    """

    def execute(self):
        """
        @method DeleteEmployeeDataService.execute
        @story US-API07-003
        """
        # TODO: step 1: Open one unit of work with the tenant set for row-level security (control A01, A04). (uses UnitOfWorkService.run, TenantScopeService.apply_tenant (EPIC-SEC-01))
        # TODO: step 2: `_find_employee`: look up by tenant, id and group through the port; none gives `EmployeeNotFoundException` (the same for unknown, other tenant, already deleted; control A04 repeat has no second effect). (uses EmployeeErasurePort.find)
        # TODO: step 3: `_remove_data`: delete templates, the employee row and the cache entry; the vector index entry goes with the row (control A02: no template remains in live store, index or cache). (uses EmployeeErasurePort.remove_all, EmployeeErasureService.remove_all)
        # TODO: step 4: `_write_record`: insert the deletion record with id, requester, completion time and scope; no name, no template (control A02 minimisation). (uses DeletionRecordRepository.add)
        # TODO: step 5: Write the audit entry inside the same unit (C-API07-04); if the log store cannot be written the whole deletion fails (control A09). (uses DeletionAuditService.record_done)
        # TODO: step 6: Commit; return the deletion record id. (uses UnitOfWorkService)
        # TODO: step 7: `_fail`: on any error roll back every earlier write, leave no record, write the failed entry in a new short transaction, raise `SERVICE_UNAVAILABLE` (control A04). (uses DeletionAuditService.record_failed, base exception (EPIC-SEC-01))
        raise NotImplementedError

    def _find_employee(self):
        """
        @method DeleteEmployeeDataService._find_employee
        @story US-API07-003
        """
        # TODO: All-or-nothing deletion: every earlier write undone on failure; no record left
        raise NotImplementedError

    def _remove_data(self):
        """
        @method DeleteEmployeeDataService._remove_data
        @story US-API07-003
        """
        # TODO: All-or-nothing deletion: every earlier write undone on failure; no record left
        raise NotImplementedError

    def _write_record(self):
        """
        @method DeleteEmployeeDataService._write_record
        @story US-API07-003
        """
        # TODO: All-or-nothing deletion: every earlier write undone on failure; no record left
        raise NotImplementedError

