"""
@file     apps/admin_api/schemas/employees/enrol_response_schema.py
@module   Access control
@description
  Tenant Admin enrols one employee with a photo (server).
  In plain words: Tenant Admin enrols one employee with a photo (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@lld-file docs/modules/TEN/lld/EPIC-TEN-03/LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-03/pseudo-code/apps/admin_api/schemas/employees/enrol_response_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN03-001
@subtask  ST-TEN03-001-BE-15
@contract C-TEN03-01
"""

class EnrolEmployeeResponse:
    """
    @class EnrolEmployeeResponse
    @story US-TEN03-001
    @subtask ST-TEN03-001-BE-15
    @contract C-TEN03-01
    In plain words: Tenant Admin enrols one employee with a photo (server).
    @dependencies none
    Class RTM: US-TEN03-001 | ST-TEN03-001-BE-15 | C-TEN03-01
    """

    def employee_id(self):
        """
        @method EnrolEmployeeResponse.employee_id
        @story US-TEN03-001
        """
        # TODO: steps of EnrolEmployeeResponse.employee_id as the LLD slice describes them
        raise NotImplementedError

    def group_id(self):
        """
        @method EnrolEmployeeResponse.group_id
        @story US-TEN03-001
        """
        # TODO: steps of EnrolEmployeeResponse.group_id as the LLD slice describes them
        raise NotImplementedError

    def quality(self):
        """
        @method EnrolEmployeeResponse.quality
        @story US-TEN03-001
        """
        # TODO: steps of EnrolEmployeeResponse.quality as the LLD slice describes them
        raise NotImplementedError

    def tier(self):
        """
        @method EnrolEmployeeResponse.tier
        @story US-TEN03-001
        """
        # TODO: steps of EnrolEmployeeResponse.tier as the LLD slice describes them
        raise NotImplementedError

