"""
@file     tests/e2e/test_admin_second_factor.py
@module   Access control
@description
  Check administrator second factor and sign-in limits.
  In plain words: Check administrator second factor and sign-in limits. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/tests/e2e/test_admin_second_factor.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-011
@subtask  ST-API09-011-IN-02
"""

class TestAdminSecondFactor:
    """
    @class TestAdminSecondFactor
    @story US-API09-011
    @subtask ST-API09-011-IN-02
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_right_password_without_valid_code_creates_no_session(self):
        """
        @tc TC-API09-011-E01
        @story US-API09-011
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

