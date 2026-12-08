"""
@file     libs/employees/errors/duplicate_employee_exception.py
@module   Device API: enrolment
@description
  Raised when two enrolments create the same employee at the same moment.
  In plain words: the database refused the second row; the caller may send the request again and it will update the existing employee.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/employees/errors/duplicate_employee_exception.py
@lld-synced v0.1
@status   built
@story    US-API01-005
@subtask  ST-API01-005-BE-07
"""
from libs.common import BaseApiException


class DuplicateEmployeeException(BaseApiException):
    """
    @class DuplicateEmployeeException
    @story US-API01-005
    @subtask ST-API01-005-BE-07
    In plain words: reason code DUPLICATE_EMPLOYEE, HTTP 409; the whole enrolment is rolled back, nothing is half saved.
    @dependencies BaseApiException
    Class RTM: US-API01-005 | ST-API01-005-BE-07 | no contract
    """

    code = "DUPLICATE_EMPLOYEE"
    http_status = 409
    message = "This employee was created at the same moment by another request. Send the request again."
