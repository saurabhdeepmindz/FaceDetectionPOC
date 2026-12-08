"""
@file     tests/security/test_enrol_image_content.py
@module   Error handling
@description
  Enrolment photos are handled the same way and checked by content.
  In plain words: Enrolment photos are handled the same way and checked by content. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/tests/security/test_enrol_image_content.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-006
@subtask  ST-API07-006-BE-05
"""

class TestEnrolImageContent:
    """
    @class TestEnrolImageContent
    @story US-API07-006
    @subtask ST-API07-006-BE-05
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_not_jpeg_png_webp_refused(self):
        """
        @tc TC-API07-006-S01
        @story US-API07-006
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_oversize_and_damaged_refused_nothing_stored(self):
        """
        @tc TC-API07-006-S01
        @story US-API07-006
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

