"""
@file     apps/recognition_api/schemas/liveness/test_liveness_request_schema.py
@module   Error handling
@description
  Integrator developer gets clean validation of every field and image.
  In plain words: Integrator developer gets clean validation of every field and image. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/apps/recognition_api/schemas/liveness/test_liveness_request_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-API03-010
@subtask  ST-API03-010-BE-02
"""

class TestLivenessRequest:
    """
    @class TestLivenessRequest
    @story US-API03-010
    @subtask ST-API03-010-BE-02
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_frames_2_to_5(self):
        """
        @tc TC-API03-010-C01
        @story US-API03-010
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_url_is_invalid_image(self):
        """
        @tc TC-API03-010-S01
        @story US-API03-010
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_unknown_field_refused(self):
        """
        @tc TC-API03-010-S02
        @story US-API03-010
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

