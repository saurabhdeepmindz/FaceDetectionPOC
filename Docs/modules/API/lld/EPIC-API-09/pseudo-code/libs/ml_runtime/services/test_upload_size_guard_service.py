"""
@file     libs/ml_runtime/services/test_upload_size_guard_service.py
@module   Access control
@description
  Request size and rate limits on every call.
  In plain words: Request size and rate limits on every call. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/libs/ml_runtime/services/test_upload_size_guard_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-001
@subtask  ST-API09-001-BE-06
@contract C-API09-01
"""

class TestUploadSizeGuard:
    """
    @class TestUploadSizeGuard
    @story US-API09-001
    @subtask ST-API09-001-BE-06
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_over_12mb_refused(self):
        """
        @tc TC-API09-001-J01
        @story US-API09-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_1280_downscale(self):
        """
        @tc TC-API09-001-J02
        @story US-API09-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_small_image_untouched(self):
        """
        @tc TC-API09-001-J01
        @story US-API09-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

