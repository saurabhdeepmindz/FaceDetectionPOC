"""
@file     tests/api/test_secret_rotation.py
@module   Access control
@description
  Secrets come from the secret store and never from code.
  In plain words: Secrets come from the secret store and never from code. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/tests/api/test_secret_rotation.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-013
@subtask  ST-API08-013-BE-05
@contract C-API08-05
"""

class TestSecretRotation:
    """
    @class TestSecretRotation
    @story US-API08-013
    @subtask ST-API08-013-BE-05
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_rotated_secret_used_after_restart_without_rebuild(self):
        """
        @tc TC-API08-013-P01
        @story US-API08-013
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_missing_secret_stops_start(self):
        """
        @tc TC-API08-013-P02
        @story US-API08-013
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_missing_secret_message_clear(self):
        """
        @tc TC-API08-013-P03
        @story US-API08-013
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

