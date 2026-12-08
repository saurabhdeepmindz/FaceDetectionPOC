"""
@file     libs/liveness/services/test_challenge_service.py
@module   Device API: live person
@description
  Tests of the single-use challenge.
  In plain words: issue, use once, other tenant, expiry, two at once, flash colours.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/services/test_challenge_service.py
@lld-synced v0.1
@status   built
@story    US-API03-006
@subtask  ST-API03-006-BE-04
@contract C-API03-02
"""

import threading

import pytest

from libs.common import FakeClock
from libs.liveness import ChallengeService, InvalidChallengeException
from tests.security.helpers.memory_challenge_store import MemoryChallengeStore


def service():
    clock = FakeClock()
    return ChallengeService(MemoryChallengeStore(clock), clock), clock


class TestChallengeService:
    """
    @class TestChallengeService
    @story US-API03-006
    @subtask ST-API03-006-BE-04
    In plain words: the tests of the challenge service.
    """

    def test_issue_gives_a_random_id_that_ends_in_45_seconds(self):
        """
        @tc TC-API03-006-J01
        @story US-API03-006
        """
        svc, clock = service()
        a, b = svc.issue("t1"), svc.issue("t1")
        assert a.challenge_id != b.challenge_id and len(a.challenge_id) >= 24 and a.flash_sequence is None
        assert (a.expires_at - clock.now_utc()).total_seconds() == 45

    def test_flash_sequence_only_when_asked(self):
        """
        @tc TC-API03-006-C02
        @story US-API03-006
        """
        svc, _ = service()
        seq = svc.issue("t1", with_flash=True).flash_sequence
        assert seq is not None and len(seq) == 4 and set(seq) <= {"red", "green", "blue", "yellow", "white"}

    def test_works_once(self):
        """
        @tc TC-API03-006-P01
        @story US-API03-006
        """
        svc, _ = service()
        c = svc.issue("t1")
        svc.consume("t1", c.challenge_id)
        with pytest.raises(InvalidChallengeException) as seen:
            svc.consume("t1", c.challenge_id)
        assert seen.value.code == "INVALID_OR_REPLAYED_CHALLENGE" and seen.value.http_status == 422

    def test_another_tenant_is_refused_and_the_challenge_is_burned(self):
        """
        @tc TC-API03-006-S01
        @story US-API03-006
        @owasp A01 AC-SEC-API-03-14
        """
        svc, _ = service()
        c = svc.issue("t1")
        assert svc.accepts("t2", c.challenge_id) is False
        assert svc.accepts("t1", c.challenge_id) is False

    def test_expired_and_unknown_are_refused_alike(self):
        """
        @tc TC-API03-006-S02
        @story US-API03-006
        """
        svc, clock = service()
        c = svc.issue("t1")
        clock.advance(seconds=45)
        errors = []
        for cid in (c.challenge_id, "never-issued"):
            with pytest.raises(InvalidChallengeException) as seen:
                svc.consume("t1", cid)
            errors.append((seen.value.code, seen.value.message, seen.value.hint))
        assert errors[0] == errors[1]

    def test_two_calls_at_once_give_one_winner(self):
        """
        @tc TC-API03-006-S03
        @story US-API03-006
        """
        svc, _ = service()
        c = svc.issue("t1")
        wins = []
        gate = threading.Barrier(8)

        def go():
            gate.wait()
            wins.append(svc.accepts("t1", c.challenge_id))

        threads = [threading.Thread(target=go) for _ in range(8)]
        [t.start() for t in threads]
        [t.join() for t in threads]
        assert wins.count(True) == 1
