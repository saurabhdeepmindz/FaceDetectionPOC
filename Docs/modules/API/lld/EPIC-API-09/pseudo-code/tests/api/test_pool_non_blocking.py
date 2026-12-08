"""
@file     tests/api/test_pool_non_blocking.py
@module   Input handling
@description
  Heavy image work does not block other requests.
  In plain words: Heavy image work does not block other requests. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/tests/api/test_pool_non_blocking.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-002
@subtask  ST-API09-002-BE-04
"""

class TestPoolNonBlocking:
    """
    @class TestPoolNonBlocking
    @story US-API09-002
    @subtask ST-API09-002-BE-04
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_light_request_answers_during_heavy_load(self):
        """
        @tc TC-API09-002-P01
        @story US-API09-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

