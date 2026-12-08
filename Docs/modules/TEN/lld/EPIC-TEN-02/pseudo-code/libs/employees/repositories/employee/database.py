"""
@file     libs/employees/repositories/employee/database.py
@module   Access control
@description
  Tenant Admin or Viewer lists, searches and filters employees (server).
  In plain words: Tenant Admin or Viewer lists, searches and filters employees (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-02
@lld-file docs/modules/TEN/lld/EPIC-TEN-02/LLD-EPIC-TEN-02-employee-list-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-02/pseudo-code/libs/employees/repositories/employee/database.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN02-001
@subtask  ST-TEN02-001-BE-15
@contract C-TEN02-01
"""

class DatabaseEmployeeRepository:
    """
    @class DatabaseEmployeeRepository
    @story US-TEN02-001
    @subtask ST-TEN02-001-BE-15
    @contract C-TEN02-01
    @owasp A01 AC-SEC-TEN-09-01
    @owasp A01 AC-SEC-TEN-09-01
    In plain words: Tenant Admin or Viewer lists, searches and filters employees (server).
    @dependencies none
    Class RTM: US-TEN02-001 | ST-TEN02-001-BE-15 | C-TEN02-01 | A01 AC-SEC-TEN-09-01; A01 AC-SEC-TEN-09-01
    """

    def search(self):
        """
        @method DatabaseEmployeeRepository.search
        @story US-TEN02-001
        """
        # TODO: A user of tenant A cannot list, edit, deactivate or delete a tenant B employee; the tenant filter comes from the session
        raise NotImplementedError

    def count_total(self):
        """
        @method DatabaseEmployeeRepository.count_total
        @story US-TEN02-001
        """
        # TODO: A user of tenant A cannot list, edit, deactivate or delete a tenant B employee; the tenant filter comes from the session
        raise NotImplementedError

class DatabaseEmployeeRepository:
    """
    @class DatabaseEmployeeRepository
    @story US-TEN02-002
    @subtask ST-TEN02-002-BE-06
    @contract C-TEN02-02
    @owasp A01 AC-SEC-TEN-09-01
    @owasp A01 AC-SEC-TEN-09-01
    In plain words: Tenant Admin changes an employee's name, group and custom details (server).
    @dependencies none
    Class RTM: US-TEN02-002 | ST-TEN02-002-BE-06 | C-TEN02-02 | A01 AC-SEC-TEN-09-01; A01 AC-SEC-TEN-09-01
    """

    def update_details(self):
        """
        @method DatabaseEmployeeRepository.update_details
        @story US-TEN02-002
        """
        # TODO: A user of tenant A cannot list, edit, deactivate or delete a tenant B employee; the tenant filter comes from the session
        raise NotImplementedError

    def get(self):
        """
        @method DatabaseEmployeeRepository.get
        @story US-TEN02-002
        """
        # TODO: A user of tenant A cannot list, edit, deactivate or delete a tenant B employee; the tenant filter comes from the session
        raise NotImplementedError

class DatabaseEmployeeRepository:
    """
    @class DatabaseEmployeeRepository
    @story US-TEN02-003
    @subtask ST-TEN02-003-BE-03
    @contract C-TEN02-03
    @owasp A01 AC-SEC-TEN-09-01
    @owasp A01 AC-SEC-TEN-09-01
    In plain words: Tenant Admin deactivates or reactivates an employee (server).
    @dependencies none
    Class RTM: US-TEN02-003 | ST-TEN02-003-BE-03 | C-TEN02-03 | A01 AC-SEC-TEN-09-01; A01 AC-SEC-TEN-09-01
    """

    def set_state(self):
        """
        @method DatabaseEmployeeRepository.set_state
        @story US-TEN02-003
        """
        # TODO: A user of tenant A cannot list, edit, deactivate or delete a tenant B employee; the tenant filter comes from the session
        raise NotImplementedError

