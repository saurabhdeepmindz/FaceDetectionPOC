"""
@file     apps/admin_api/schemas/employees/employee_schema.py
@module   Admin API
@description
  The bodies of the employee routes.
  In plain words: edit takes the name, the group, the custom details and the version the page was opened with; the state change takes one state; nothing else is accepted.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN02-002, US-TEN02-003
@subtask  ST-TEN02-002-BE-01
@contract C-TEN02-01
@owasp   A01 A03 AC-SEC-TEN-09-04
"""
from pydantic import Field, StrictStr

from libs.common import StrictRequestModel


class EmployeeEditSchema(StrictRequestModel):
    """
    @class EmployeeEditSchema
    @story US-TEN02-002
    @subtask ST-TEN02-002-BE-01
    In plain words: `name`, `group_id`, `custom_details` and `version`; the service holds the character rules. The employee ID is not here: it cannot be changed.
    """

    name: StrictStr = Field(min_length=1, max_length=200)
    group_id: StrictStr = Field(min_length=1, max_length=64)
    custom_details: StrictStr = Field(default="", max_length=1000)
    version: StrictStr = Field(min_length=1, max_length=64)


class EmployeeStateSchema(StrictRequestModel):
    """
    @class EmployeeStateSchema
    @story US-TEN02-003
    @subtask ST-TEN02-002-BE-01
    In plain words: `state` is `active` or `deactivated`.
    """

    state: StrictStr = Field(min_length=1, max_length=16)


class EmployeeEnrolSchema(StrictRequestModel):
    """
    @class EmployeeEnrolSchema
    @story US-TEN03-001
    @subtask ST-TEN03-001-BE-02
    In plain words: `employee_id`, `name`, `group_id`, optional `custom_details` and one `image` (plain base64). The tenant is never in the body; the service holds the character rules.
    """

    employee_id: StrictStr = Field(min_length=1, max_length=64)
    name: StrictStr = Field(min_length=1, max_length=200)
    group_id: StrictStr = Field(min_length=1, max_length=64)
    custom_details: StrictStr = Field(default="", max_length=1000)
    image: StrictStr = Field(min_length=1, max_length=7_000_000)


class EmployeePhotoSchema(StrictRequestModel):
    """
    @class EmployeePhotoSchema
    @story US-TEN03-002
    @subtask ST-TEN03-001-BE-02
    In plain words: only `image` (plain base64); who the photo belongs to is the path.
    """

    image: StrictStr = Field(min_length=1, max_length=7_000_000)
