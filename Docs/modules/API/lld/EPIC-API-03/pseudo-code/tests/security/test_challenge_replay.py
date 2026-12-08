"""
@file     tests/security/test_challenge_replay.py
@module   Security test set
@description
  Test engineer measures spoof acceptance, wrong refusals and single-photo time.
  In plain words: Test engineer measures spoof acceptance, wrong refusals and single-photo time. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/tests/security/test_challenge_replay.py
@lld-synced v0.1
@status   pseudo
@story    US-API03-015
@subtask  ST-API03-015-IN-01
@contract C-API03-02
"""

class TestChallengeReplay:
    """
    @class TestChallengeReplay
    @story US-API03-015
    @subtask ST-API03-015-IN-01
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_second_use_refused(self):
        """
        @tc TC-API03-015-S01
        @story US-API03-015
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_two_calls_one_wins(self):
        """
        @tc TC-API03-015-S01
        @story US-API03-015
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_other_tenant_refused(self):
        """
        @tc TC-API03-015-S01
        @story US-API03-015
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_expired_refused(self):
        """
        @tc TC-API03-015-S01
        @story US-API03-015
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

