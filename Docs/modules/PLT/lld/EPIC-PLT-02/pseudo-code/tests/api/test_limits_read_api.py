"""
@file     tests/api/test_limits_read_api.py
@module   Access control
@description
  Platform user reads the limits and capabilities of a tenant.
  In plain words: Platform user reads the limits and capabilities of a tenant. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@lld-file docs/modules/PLT/lld/EPIC-PLT-02/LLD-EPIC-PLT-02-limits-and-features-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-02/pseudo-code/tests/api/test_limits_read_api.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT02-001
@subtask  ST-PLT02-001-BE-09
@contract C-PLT02-01
"""

class TestLimitsReadApi:
    """
    @class TestLimitsReadApi
    @story US-PLT02-001
    @subtask ST-PLT02-001-BE-09
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_read_limits_ok(self):
        """
        @tc TC-PLT02-001-P01
        @story US-PLT02-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_read_limits_tenant_role_refused(self):
        """
        @tc TC-PLT02-001-P02
        @story US-PLT02-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_read_unknown_or_offboarded_404(self):
        """
        @tc TC-PLT02-001-P01
        @story US-PLT02-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_support_may_read(self):
        """
        @tc TC-PLT02-001-P02
        @story US-PLT02-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

