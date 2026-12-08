"""
@file     tests/security/test_platform_usage_access.py
@module   Front-end shared pieces
@description
  .test_tenant_roles_refused; .test_reads_only; .test_each_refusal_audited.
  In plain words: .test_tenant_roles_refused; .test_reads_only; .test_each_refusal_audited. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@lld-file docs/modules/PLT/lld/EPIC-PLT-03/LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-03/pseudo-code/tests/security/test_platform_usage_access.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT03-014
@subtask  ST-PLT03-014-IN-01
@contract C-PLT03-01
"""

class TestPlatformRouteAccess:
    """
    @class TestPlatformRouteAccess
    @story US-PLT03-014
    @subtask ST-PLT03-014-IN-01
    @owasp A01 AC-SEC-PLT-02-03
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_support_cannot_change_tenants(self):
        """
        @tc TC-PLT03-014-S01
        @story US-PLT03-014
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

