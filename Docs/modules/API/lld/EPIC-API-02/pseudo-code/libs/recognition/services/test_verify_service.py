"""
@file     libs/recognition/services/test_verify_service.py
@module   Access control
@description
  Integrator developer verifies a person against one named employee.
  In plain words: Integrator developer verifies a person against one named employee. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/recognition/services/test_verify_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API02-001
@subtask  ST-API02-001-BE-09
@contract C-API02-01
"""

class TestVerifyService:
    """
    @class TestVerifyService
    @story US-API02-001
    @subtask ST-API02-001-BE-09
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_only_named_employee_compared(self):
        """
        @tc TC-API02-001-J01
        @story US-API02-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_not_enrolled_same_for_other_tenant(self):
        """
        @tc TC-API02-001-J02
        @story US-API02-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_non_match_is_normal(self):
        """
        @tc TC-API02-001-J03
        @story US-API02-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_no_vector_in_result(self):
        """
        @tc TC-API02-001-J04
        @story US-API02-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

