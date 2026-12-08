"""
@file     tests/security/test_admin_signin_limits.py
@module   Access control
@description
  Check administrator second factor and sign-in limits.
  In plain words: Check administrator second factor and sign-in limits. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/tests/security/test_admin_signin_limits.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-011
@subtask  ST-API09-011-IN-01
"""

class TestAdminSignInLimits:
    """
    @class TestAdminSignInLimits
    @story US-API09-011
    @subtask ST-API09-011-IN-01
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_five_wrong_signins_lock_and_message_does_not_reveal_account(self):
        """
        @tc TC-API09-011-S01
        @story US-API09-011
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

