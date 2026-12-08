"""
@file     tests/security/test_console_delete_roles.py
@module   Input handling
@description
  Delete an employee's face data from the console.
  In plain words: Delete an employee's face data from the console. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/tests/security/test_console_delete_roles.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-002
@subtask  ST-API07-002-BE-06
@contract C-API07-02
"""

class TestConsoleDeleteRoles:
    """
    @class TestConsoleDeleteRoles
    @story US-API07-002
    @subtask ST-API07-002-BE-06
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_viewer_forbidden_on_direct_call(self):
        """
        @tc TC-API07-002-S01
        @story US-API07-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_platform_user_forbidden(self):
        """
        @tc TC-API07-002-S02
        @story US-API07-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_ended_session_unauthorized(self):
        """
        @tc TC-API07-002-S01
        @story US-API07-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

