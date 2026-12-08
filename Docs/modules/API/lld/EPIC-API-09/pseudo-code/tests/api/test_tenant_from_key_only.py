"""
@file     tests/api/test_tenant_from_key_only.py
@module   Platform security
@description
  Every query is limited to the key's tenant, with one negative test per resource.
  In plain words: Every query is limited to the key's tenant, with one negative test per resource. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/tests/api/test_tenant_from_key_only.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-009
@subtask  ST-API09-009-BE-05
"""

class TestTenantFromKeyOnly:
    """
    @class TestTenantFromKeyOnly
    @story US-API09-009
    @subtask ST-API09-009-BE-05
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_tenant_never_read_from_request(self):
        """
        @tc TC-API09-009-P01
        @story US-API09-009
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

