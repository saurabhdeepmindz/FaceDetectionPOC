"""
@file     tests/security/test_size_and_rate_limits.py
@module   Access control
@description
  Request size and rate limits on every call.
  In plain words: Request size and rate limits on every call. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/tests/security/test_size_and_rate_limits.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-001
@subtask  ST-API09-001-BE-08
@contract C-API09-01
"""

class TestSizeAndRateLimits:
    """
    @class TestSizeAndRateLimits
    @story US-API09-001
    @subtask ST-API09-001-BE-08
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_gzip_bomb_stops_at_decompressed_limit(self):
        """
        @tc TC-API09-001-S01
        @story US-API09-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_one_key_flood_does_not_slow_other_key(self):
        """
        @tc TC-API09-001-S02
        @story US-API09-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_refusals_use_standard_body(self):
        """
        @tc TC-API09-001-S03
        @story US-API09-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

