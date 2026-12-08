"""
@file     tests/security/test_tenant_isolation.py
@module   Input handling
@description
  Tenants are kept apart on every call.
  In plain words: Tenants are kept apart on every call. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/tests/security/test_tenant_isolation.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-002
@subtask  ST-API08-002-BE-03
"""

class TestTenantIsolation:
    """
    @class TestTenantIsolation
    @story US-API08-002
    @subtask ST-API08-002-BE-03
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_other_tenant_id_in_path_query_body_ignored_or_refused(self):
        """
        @tc TC-API08-002-S01
        @story US-API08-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_each_api_returns_only_own_data(self):
        """
        @tc TC-API08-002-S02
        @story US-API08-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

