"""
@file     libs/ml_runtime/services/test_inference_pool_service.py
@module   Input handling
@description
  Heavy image work does not block other requests.
  In plain words: Heavy image work does not block other requests. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/libs/ml_runtime/services/test_inference_pool_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-002
@subtask  ST-API09-002-BE-03
"""

class TestInferencePoolService:
    """
    @class TestInferencePoolService
    @story US-API09-002
    @subtask ST-API09-002-BE-03
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_excess_refused_not_queued_forever(self):
        """
        @tc TC-API09-002-J01
        @story US-API09-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

