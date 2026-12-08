"""
@file     tests/data/images/make_upload_test_set.py
@module   Input handling
@description
  writes wrong type, oversize, unsafe name, damaged, valid images.
  In plain words: writes wrong type, oversize, unsafe name, damaged, valid images. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/data/images/make_upload_test_set.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-008
@subtask  ST-SEC01-008-BE-04
"""

class UploadTestSetBuilder:
    """
    @class UploadTestSetBuilder
    @story US-SEC01-008
    @subtask ST-SEC01-008-BE-04
    In plain words: writes wrong type, oversize, unsafe name, damaged, valid images.
    @dependencies none
    Class RTM: US-SEC01-008 | ST-SEC01-008-BE-04 | no contract
    """

    def build(self, folder):
        """
        @method UploadTestSetBuilder.build
        @story US-SEC01-008
        """
        # TODO: steps of UploadTestSetBuilder.build as the LLD slice describes them
        raise NotImplementedError

class TestImageUpload:
    """
    @class TestImageUpload
    @story US-SEC01-008
    @subtask ST-SEC01-008-BE-04
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_tc_sec01_008_s01(self):
        """
        @tc TC-SEC01-008-S01
        @story US-SEC01-008
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

