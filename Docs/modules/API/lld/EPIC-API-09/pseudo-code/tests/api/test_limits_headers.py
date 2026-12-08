"""
@file     tests/api/test_limits_headers.py
@module   Access control
@description
  Request size and rate limits on every call.
  In plain words: Request size and rate limits on every call. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/tests/api/test_limits_headers.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-001
@subtask  ST-API09-001-BE-07
@contract C-API09-01
"""

class TestLimitsHeaders:
    """
    @class TestLimitsHeaders
    @story US-API09-001
    @subtask ST-API09-001-BE-07
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_413_nothing_processed(self):
        """
        @tc TC-API09-001-P01
        @story US-API09-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_downscaled_result_normal(self):
        """
        @tc TC-API09-001-P02
        @story US-API09-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_429_with_retry_after_and_headers(self):
        """
        @tc TC-API09-001-P03
        @story US-API09-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_c_api09_01_limits_on_every_route(self):
        """
        @tc TC-API09-001-P01
        @story US-API09-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

class TestContractEveryCall:
    """
    @class TestContractEveryCall
    @story US-API09-001
    @subtask ST-API09-001-BE-07
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_tc_api09_001_p01(self):
        """
        @tc TC-API09-001-P01
        @story US-API09-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_tc_api09_001_p02(self):
        """
        @tc TC-API09-001-P02
        @story US-API09-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_tc_api09_001_p03(self):
        """
        @tc TC-API09-001-P03
        @story US-API09-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

