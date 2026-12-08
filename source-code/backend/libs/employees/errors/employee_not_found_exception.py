"""
@file     libs/employees/errors/employee_not_found_exception.py
@module   Employees
@description
  Refusal for an employee that is not in the signed-in tenant.
  In plain words: 404 EMPLOYEE_NOT_FOUND with one fixed message; another tenant's employee and an unknown one look the same.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN02-002, US-TEN02-003
@subtask  ST-TEN02-001-BE-02
@contract C-TEN02-01
"""
from libs.common import BaseApiException


class EmployeeNotFoundException(BaseApiException):
    """
    @class EmployeeNotFoundException
    @story US-TEN02-002
    @subtask ST-TEN02-001-BE-02
    @contract C-TEN02-01
    In plain words: 404 EMPLOYEE_NOT_FOUND.
    @dependencies BaseApiException
    Class RTM: US-TEN02-002 | ST-TEN02-001-BE-02 | C-TEN02-01
    """

    code = "EMPLOYEE_NOT_FOUND"
    http_status = 404
    message = "That employee was not found."
