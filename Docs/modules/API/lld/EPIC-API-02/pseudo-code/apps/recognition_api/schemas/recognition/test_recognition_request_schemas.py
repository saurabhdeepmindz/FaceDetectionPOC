"""
@file     apps/recognition_api/schemas/recognition/test_recognition_request_schemas.py
@module   Configuration and delivery
@description
  Integrator developer gets clean validation of every field and image.
  In plain words: Integrator developer gets clean validation of every field and image. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/apps/recognition_api/schemas/recognition/test_recognition_request_schemas.py
@lld-synced v0.1
@status   pseudo
@story    US-API02-010
@subtask  ST-API02-010-BE-03
"""

class TestRecognitionRequests:
    """
    @class TestRecognitionRequests
    @story US-API02-010
    @subtask ST-API02-010-BE-03
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_top_k_1_to_10(self):
        """
        @tc TC-API02-010-S01
        @story US-API02-010
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_threshold_range(self):
        """
        @tc TC-API02-010-S02
        @story US-API02-010
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_unknown_field_refused(self):
        """
        @tc TC-API02-010-S03
        @story US-API02-010
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

