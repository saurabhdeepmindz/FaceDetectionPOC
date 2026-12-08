"""
@file     libs/employees/services/enrollment_service.py
@module   Session and credentials
@description
  Integrator developer enrols an existing ID again and the face is replaced, all or nothing.
  In plain words: Integrator developer enrols an existing ID again and the face is replaced, all or nothing. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/employees/services/enrollment_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API01-005
@subtask  ST-API01-005-BE-06
@contract C-API01-01
"""

class EnrollmentService:
    """
    @class EnrollmentService
    @story US-API01-005
    @subtask ST-API01-005-BE-06
    @contract C-API01-01
    @owasp A04 AC-SEC-API-01-11
    In plain words: Integrator developer enrols an existing ID again and the face is replaced, all or nothing.
    @dependencies none
    Class RTM: US-API01-005 | ST-API01-005-BE-06 | C-API01-01 | A04 AC-SEC-API-01-11
    """

    def store(self):
        """
        @method EnrollmentService.store
        @story US-API01-005
        """
        # TODO: step 1: Open a unit of work bound to the tenant of the key (sets `app.tenant_id` for row-level security). (uses UnitOfWork.run)
        # TODO: step 2: Read the employee by (tenant, group_id, external_user_id) with a row lock. (uses EmployeeRepository.get_for_update)
        # TODO: step 3: If found and deactivated: refuse (stand-in for TBD-API01-03). If found: update name and details. If missing: create. (uses EnrollmentService._upsert_employee)
        # TODO: step 4: Mark the old template not current; write the new template as current with model version and quality figures. (uses EnrollmentService._replace_template)
        # TODO: step 5: Commit. On any failure roll back both rows and raise a 503 error; on a refused photo this method is never reached, so the old face stays. (uses UnitOfWork.run)
        # TODO: step 6: Return the template version and whether the employee was created or replaced. Images are not an input of this class. (uses EnrollResult)
        raise NotImplementedError

    def _upsert_employee(self):
        """
        @method EnrollmentService._upsert_employee
        @story US-API01-005
        """
        # TODO: Employee and template are written together or not at all; a refused photo leaves the old face
        raise NotImplementedError

    def _replace_template(self):
        """
        @method EnrollmentService._replace_template
        @story US-API01-005
        """
        # TODO: Employee and template are written together or not at all; a refused photo leaves the old face
        raise NotImplementedError

