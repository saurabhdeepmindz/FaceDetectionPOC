"""
@file     libs/employees/errors/employee_deactivated_exception.py
@module   Device API: enrolment
@description
  Raised when an enrolment names an employee who is deactivated.
  In plain words: a deactivated employee is not re-enrolled by the device API (stand-in for the open point TBD-API01-03).
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/employees/errors/employee_deactivated_exception.py
@lld-synced v0.1
@status   built
@story    US-API01-005
@subtask  ST-API01-005-BE-08
"""

from libs.common import BaseApiException


class EmployeeDeactivatedException(BaseApiException):
    """
    @class EmployeeDeactivatedException
    @story US-API01-005
    @subtask ST-API01-005-BE-08
    In plain words: reason code EMPLOYEE_DEACTIVATED, HTTP 409; the hint tells the caller to contact the administrator.
    @dependencies BaseApiException
    Class RTM: US-API01-005 | ST-API01-005-BE-08 | no contract
    """

    code = "EMPLOYEE_DEACTIVATED"
    http_status = 409
    message = "This employee is deactivated."
