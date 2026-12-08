"""
@file     libs/employees/repositories/employee/contract.py
@module   Access control
@description
  Tenant Admin enrols one employee with a photo (server).
  In plain words: Tenant Admin enrols one employee with a photo (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@lld-file docs/modules/TEN/lld/EPIC-TEN-03/LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-03/pseudo-code/libs/employees/repositories/employee/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN03-001
@subtask  ST-TEN03-001-BE-19
@contract C-TEN03-01
"""

class EmployeeRepository:
    """
    @class EmployeeRepository
    @story US-TEN03-001
    @subtask ST-TEN03-001-BE-19
    @contract C-TEN03-01
    In plain words: Tenant Admin enrols one employee with a photo (server).
    @dependencies none
    Class RTM: US-TEN03-001 | ST-TEN03-001-BE-19 | C-TEN03-01
    """

    def exists_in_tenant(self):
        """
        @method EmployeeRepository.exists_in_tenant
        @story US-TEN03-001
        """
        # TODO: steps of EmployeeRepository.exists_in_tenant as the LLD slice describes them
        raise NotImplementedError

    def insert_employee(self):
        """
        @method EmployeeRepository.insert_employee
        @story US-TEN03-001
        """
        # TODO: steps of EmployeeRepository.insert_employee as the LLD slice describes them
        raise NotImplementedError

