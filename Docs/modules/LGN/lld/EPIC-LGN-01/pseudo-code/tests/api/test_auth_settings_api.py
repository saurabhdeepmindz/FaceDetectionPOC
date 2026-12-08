"""
@file     tests/api/test_auth_settings_api.py
@module   Input handling
@description
  Platform owner changes the lock limit and the idle limit without a code change.
  In plain words: Platform owner changes the lock limit and the idle limit without a code change. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/api/test_auth_settings_api.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-005
@subtask  ST-LGN01-005-BE-03
"""

class TestAuthSettingsApi:
    """
    @class TestAuthSettingsApi
    @story US-LGN01-005
    @subtask ST-LGN01-005-BE-03
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_new_lock_limit_next_attempt(self):
        """
        @tc TC-LGN01-005-P01
        @story US-LGN01-005
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_new_idle_next_refresh(self):
        """
        @tc TC-LGN01-005-P01
        @story US-LGN01-005
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_zero_refused_at_start(self):
        """
        @tc TC-LGN01-005-P01
        @story US-LGN01-005
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_change_is_audited(self):
        """
        @tc TC-LGN01-005-P01
        @story US-LGN01-005
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

