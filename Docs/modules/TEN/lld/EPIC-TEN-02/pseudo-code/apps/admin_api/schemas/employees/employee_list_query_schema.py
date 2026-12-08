"""
@file     apps/admin_api/schemas/employees/employee_list_query_schema.py
@module   Access control
@description
  Tenant Admin or Viewer lists, searches and filters employees (server).
  In plain words: Tenant Admin or Viewer lists, searches and filters employees (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-02
@lld-file docs/modules/TEN/lld/EPIC-TEN-02/LLD-EPIC-TEN-02-employee-list-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-02/pseudo-code/apps/admin_api/schemas/employees/employee_list_query_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN02-001
@subtask  ST-TEN02-001-BE-09
@contract C-TEN02-01
"""

class EmployeeListQuery:
    """
    @class EmployeeListQuery
    @story US-TEN02-001
    @subtask ST-TEN02-001-BE-09
    @contract C-TEN02-01
    @owasp A03 AC-SEC-TEN-09-06
    @owasp A04 AC-SEC-TEN-09-10
    In plain words: part of Tenant Admin or Viewer lists, searches and filters employees (server).
    @dependencies none
    Class RTM: US-TEN02-001 | ST-TEN02-001-BE-09 | C-TEN02-01 | A03 AC-SEC-TEN-09-06; A04 AC-SEC-TEN-09-10
    """

    def validate_sort(self):
        """
        @method EmployeeListQuery.validate_sort
        @story US-TEN02-001
        """
        # TODO: Hostile text in q, a sort or filter name not on the allowed list, or a bad cursor is treated as plain text or refused; wildcards escaped; bound parameters only
        raise NotImplementedError

    def clamp_limit(self):
        """
        @method EmployeeListQuery.clamp_limit
        @story US-TEN02-001
        """
        # TODO: Hostile text in q, a sort or filter name not on the allowed list, or a bad cursor is treated as plain text or refused; wildcards escaped; bound parameters only
        raise NotImplementedError

    def group_id(self):
        """
        @method EmployeeListQuery.group_id
        @story US-TEN02-001
        """
        # TODO: Hostile text in q, a sort or filter name not on the allowed list, or a bad cursor is treated as plain text or refused; wildcards escaped; bound parameters only
        raise NotImplementedError

    def state(self):
        """
        @method EmployeeListQuery.state
        @story US-TEN02-001
        """
        # TODO: Hostile text in q, a sort or filter name not on the allowed list, or a bad cursor is treated as plain text or refused; wildcards escaped; bound parameters only
        raise NotImplementedError

    def sort(self):
        """
        @method EmployeeListQuery.sort
        @story US-TEN02-001
        """
        # TODO: Hostile text in q, a sort or filter name not on the allowed list, or a bad cursor is treated as plain text or refused; wildcards escaped; bound parameters only
        raise NotImplementedError

    def limit(self):
        """
        @method EmployeeListQuery.limit
        @story US-TEN02-001
        """
        # TODO: Hostile text in q, a sort or filter name not on the allowed list, or a bad cursor is treated as plain text or refused; wildcards escaped; bound parameters only
        raise NotImplementedError

    def cursor(self):
        """
        @method EmployeeListQuery.cursor
        @story US-TEN02-001
        """
        # TODO: Hostile text in q, a sort or filter name not on the allowed list, or a bad cursor is treated as plain text or refused; wildcards escaped; bound parameters only
        raise NotImplementedError

class employee_list_query_schema:
    """
    @class employee_list_query_schema
    @story US-TEN02-001
    @subtask ST-TEN02-001-BE-09
    @contract C-TEN02-01
    In plain words: part of Tenant Admin or Viewer lists, searches and filters employees (server).
    @dependencies none
    Class RTM: US-TEN02-001 | ST-TEN02-001-BE-09 | C-TEN02-01
    """

    def run(self):
        """
        @method employee_list_query_schema.run
        @story US-TEN02-001
        """
        # TODO: steps of employee_list_query_schema.run as the LLD slice describes them
        raise NotImplementedError

