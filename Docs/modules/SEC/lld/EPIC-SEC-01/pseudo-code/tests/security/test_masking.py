"""
@file     tests/security/test_masking.py
@module   Audit and logging
@description
  one case per sensitive field.
  In plain words: one case per sensitive field. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_masking.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-017
@subtask  ST-SEC01-017-BE-05
"""

class TestMasking:
    """
    @class TestMasking
    @story US-SEC01-017
    @subtask ST-SEC01-017-BE-05
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_response_leaves_out_field(self, field):
        """
        @tc TC-SEC01-017-S01
        @story US-SEC01-017
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_log_masks_field(self, field):
        """
        @tc TC-SEC01-017-S01
        @story US-SEC01-017
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

