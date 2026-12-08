"""
@file     tests/security/test_tenant_boundary_all_resources.py
@module   Platform security
@description
  Every query is limited to the key's tenant, with one negative test per resource.
  In plain words: Every query is limited to the key's tenant, with one negative test per resource. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/tests/security/test_tenant_boundary_all_resources.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-009
@subtask  ST-API09-009-BE-03
"""

class TestTenantBoundary:
    """
    @class TestTenantBoundary
    @story US-API09-009
    @subtask ST-API09-009-BE-03
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_each_resource_read_change_delete_refused_across_tenants(self):
        """
        @tc TC-API09-009-S01
        @story US-API09-009
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_every_resource_has_a_negative_test(self):
        """
        @tc TC-API09-009-S01
        @story US-API09-009
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

