"""
@file     tests/api/test_rate_limit_api.py
@module   Session and credentials
@description
  Calls over the tenant's limit are refused with 429 and the quota headers.
  In plain words: Calls over the tenant's limit are refused with 429 and the quota headers. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@lld-file docs/modules/PLT/lld/EPIC-PLT-02/LLD-EPIC-PLT-02-limits-and-features-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-02/pseudo-code/tests/api/test_rate_limit_api.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT02-005
@subtask  ST-PLT02-005-BE-08
"""

class TestRateLimitApi:
    """
    @class TestRateLimitApi
    @story US-PLT02-005
    @subtask ST-PLT02-005-BE-08
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_n_plus_one_is_429(self):
        """
        @tc TC-PLT02-005-P01
        @story US-PLT02-005
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_headers_on_every_reply(self):
        """
        @tc TC-PLT02-005-P02
        @story US-PLT02-005
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_tenant_b_not_slowed(self):
        """
        @tc TC-PLT02-005-P03
        @story US-PLT02-005
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_counter_store_down_refuses(self):
        """
        @tc TC-PLT02-005-P01
        @story US-PLT02-005
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

