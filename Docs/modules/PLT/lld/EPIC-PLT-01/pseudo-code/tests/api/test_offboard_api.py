"""
@file     tests/api/test_offboard_api.py
@module   Audit and logging
@description
  Platform administrator offboards a tenant after a confirmation.
  In plain words: Platform administrator offboards a tenant after a confirmation. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/tests/api/test_offboard_api.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT01-005
@subtask  ST-PLT01-005-BE-07
@contract C-PLT01-05
"""

class TestOffboardApi:
    """
    @class TestOffboardApi
    @story US-PLT01-005
    @subtask ST-PLT01-005-BE-07
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_offboard_ok(self):
        """
        @tc TC-PLT01-005-P01
        @story US-PLT01-005
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_wrong_code_nothing_deleted(self):
        """
        @tc TC-PLT01-005-P02
        @story US-PLT01-005
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_no_reason_400(self):
        """
        @tc TC-PLT01-005-P03
        @story US-PLT01-005
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_forced_failure_rolls_back(self):
        """
        @tc TC-PLT01-005-P04
        @story US-PLT01-005
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_twice_one_run(self):
        """
        @tc TC-PLT01-005-P01
        @story US-PLT01-005
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_offboarded_refused_again(self):
        """
        @tc TC-PLT01-005-P02
        @story US-PLT01-005
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_usage_retained(self):
        """
        @tc TC-PLT01-005-P03
        @story US-PLT01-005
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

