"""
@file     libs/privacy/services/test_delete_employee_data_service.py
@module   Session and credentials
@description
  Deletion service: all-or-nothing removal and deletion record.
  In plain words: Deletion service: all-or-nothing removal and deletion record. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/libs/privacy/services/test_delete_employee_data_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-003
@subtask  ST-API07-003-BE-13
@contract C-API07-03
"""

class TestDeleteEmployeeDataService:
    """
    @class TestDeleteEmployeeDataService
    @story US-API07-003
    @subtask ST-API07-003-BE-13
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_removes_all_and_writes_record(self):
        """
        @tc TC-API07-003-J01
        @story US-API07-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_rollback_on_each_failing_step(self):
        """
        @tc TC-API07-003-J01
        @story US-API07-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_second_call_not_found(self):
        """
        @tc TC-API07-003-J01
        @story US-API07-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_deactivated_is_not_deleted(self):
        """
        @tc TC-API07-003-J01
        @story US-API07-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

