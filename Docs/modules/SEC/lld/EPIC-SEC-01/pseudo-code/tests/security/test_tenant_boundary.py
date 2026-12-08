"""
@file     tests/security/test_tenant_boundary.py
@module   Access control
@description
  (two tenants, every table, every role).
  In plain words: (two tenants, every table, every role). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_tenant_boundary.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-08
"""

class TestTenantBoundary:
    """
    @class TestTenantBoundary
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-08
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_changed_id_returns_nothing(self, resource):
        """
        @tc TC-SEC01-002-S01
        @story US-SEC01-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_rls_second_lock(self, table):
        """
        @tc TC-SEC01-002-S01
        @story US-SEC01-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

