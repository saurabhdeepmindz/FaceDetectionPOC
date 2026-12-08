"""
@file     libs/employees/repositories/employee/contract.py
@module   Access control
@description
  Tenant Admin or Viewer lists, searches and filters employees (server).
  In plain words: Tenant Admin or Viewer lists, searches and filters employees (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-02
@lld-file docs/modules/TEN/lld/EPIC-TEN-02/LLD-EPIC-TEN-02-employee-list-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-02/pseudo-code/libs/employees/repositories/employee/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN02-001
@subtask  ST-TEN02-001-BE-14
@contract C-TEN02-01
"""

class EmployeeRepository:
    """
    @class EmployeeRepository
    @story US-TEN02-001
    @subtask ST-TEN02-001-BE-14
    @contract C-TEN02-01
    In plain words: Tenant Admin or Viewer lists, searches and filters employees (server).
    @dependencies none
    Class RTM: US-TEN02-001 | ST-TEN02-001-BE-14 | C-TEN02-01
    """

    def search(self):
        """
        @method EmployeeRepository.search
        @story US-TEN02-001
        """
        # TODO: steps of EmployeeRepository.search as the LLD slice describes them
        raise NotImplementedError

    def count_total(self):
        """
        @method EmployeeRepository.count_total
        @story US-TEN02-001
        """
        # TODO: steps of EmployeeRepository.count_total as the LLD slice describes them
        raise NotImplementedError

    def get(self):
        """
        @method EmployeeRepository.get
        @story US-TEN02-001
        """
        # TODO: steps of EmployeeRepository.get as the LLD slice describes them
        raise NotImplementedError

    def update_details(self):
        """
        @method EmployeeRepository.update_details
        @story US-TEN02-001
        """
        # TODO: steps of EmployeeRepository.update_details as the LLD slice describes them
        raise NotImplementedError

    def set_state(self):
        """
        @method EmployeeRepository.set_state
        @story US-TEN02-001
        """
        # TODO: steps of EmployeeRepository.set_state as the LLD slice describes them
        raise NotImplementedError

