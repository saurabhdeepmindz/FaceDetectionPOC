"""
@file     tests/api/test_create_tenant_api.py
@module   Input handling
@description
  Platform administrator creates a tenant with limits and a first administrator.
  In plain words: Platform administrator creates a tenant with limits and a first administrator. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/tests/api/test_create_tenant_api.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-12
@contract C-PLT01-02
"""

class TestCreateTenantApi:
    """
    @class TestCreateTenantApi
    @story US-PLT01-002
    @subtask ST-PLT01-002-BE-12
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_create_ok(self):
        """
        @tc TC-PLT01-002-P01
        @story US-PLT01-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_validation_names_every_field(self):
        """
        @tc TC-PLT01-002-P02
        @story US-PLT01-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_duplicate_short_code_409(self):
        """
        @tc TC-PLT01-002-P03
        @story US-PLT01-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_double_send_one_tenant(self):
        """
        @tc TC-PLT01-002-P04
        @story US-PLT01-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_two_same_code_race(self):
        """
        @tc TC-PLT01-002-P05
        @story US-PLT01-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_rollback_when_first_admin_fails(self):
        """
        @tc TC-PLT01-002-P01
        @story US-PLT01-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_view_only_refused(self):
        """
        @tc TC-PLT01-002-P02
        @story US-PLT01-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_hostile_text_is_plain(self):
        """
        @tc TC-PLT01-002-P03
        @story US-PLT01-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

