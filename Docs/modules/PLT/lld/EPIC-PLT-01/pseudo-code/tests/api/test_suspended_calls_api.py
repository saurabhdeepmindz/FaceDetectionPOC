"""
@file     tests/api/test_suspended_calls_api.py
@module   Platform security
@description
  A suspended or offboarded tenant's device calls are refused at once.
  In plain words: A suspended or offboarded tenant's device calls are refused at once. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/tests/api/test_suspended_calls_api.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT01-012
@subtask  ST-PLT01-012-IN-02
"""

class TestSuspendedCallsApi:
    """
    @class TestSuspendedCallsApi
    @story US-PLT01-012
    @subtask ST-PLT01-012-IN-02
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_suspend_refuses_every_key_incl_cached(self):
        """
        @tc TC-PLT01-012-P01
        @story US-PLT01-012
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_reactivate_allows(self):
        """
        @tc TC-PLT01-012-P02
        @story US-PLT01-012
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_offboard_refuses_and_removes(self):
        """
        @tc TC-PLT01-012-P03
        @story US-PLT01-012
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_cache_not_cleared_fails(self):
        """
        @tc TC-PLT01-012-P01
        @story US-PLT01-012
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

