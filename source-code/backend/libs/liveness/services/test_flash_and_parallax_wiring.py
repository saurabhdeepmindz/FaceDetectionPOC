"""
@file     libs/liveness/services/test_flash_and_parallax_wiring.py
@module   Device API: live person
@description
  Tests of how the nose parallax and the flash colours reach the burst check and the challenge id (R114).
  In plain words: a challenge asked for with flash colours carries them in its id and gives the same four colours every time; the burst check passes the colours to the signals, adds the parallax and refuses a flat, dull burst.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.2.md
@pseudo-source none (R114)
@lld-synced v0.2
@status   built
@story    US-API03-021
@subtask  ST-API03-021-BE-03
"""
from libs.common import FakeClock
from libs.liveness import BurstLivenessService, ChallengeService, LivenessInput, flash_sequence_for
from libs.ml_runtime import BurstSignals, DecodedImage, ParallaxReading
from tests.security.helpers.memory_challenge_store import MemoryChallengeStore

PICTURES = [DecodedImage(10, 10, None) for _ in range(4)]


def service():
    clock = FakeClock()
    return ChallengeService(MemoryChallengeStore(clock), clock)


class TestChallengeId:
    def test_a_flash_challenge_has_its_colours_in_its_id_and_they_never_change(self):
        """@tc TC-API03-021-C01"""
        issued = service().issue("t1", with_flash=True)
        assert issued.challenge_id.startswith("fl-") and flash_sequence_for(issued.challenge_id) == issued.flash_sequence == flash_sequence_for(issued.challenge_id)
        assert len(issued.flash_sequence) == 4

    def test_a_plain_challenge_has_no_colours_and_other_ids_are_not_flash(self):
        """@tc TC-API03-021-C02"""
        plain = service().issue("t1")
        assert not plain.challenge_id.startswith("fl-") and plain.flash_sequence is None
        assert flash_sequence_for(plain.challenge_id) is None and flash_sequence_for(None) is None and flash_sequence_for("") is None

    def test_a_flash_challenge_still_works_once_for_its_own_tenant(self):
        """@tc TC-API03-021-C03"""
        svc = service()
        issued = svc.issue("t1", with_flash=True)
        assert svc.accepts("t1", issued.challenge_id) is True and svc.accepts("t1", issued.challenge_id) is False

    def test_different_challenges_give_different_orders_over_many_tries(self):
        """@tc TC-API03-021-C04"""
        svc = service()
        assert len({svc.issue("t1", with_flash=True).flash_sequence for _ in range(20)}) > 1


class RecordingSignals:
    def __init__(self, **values):
        self.values, self.flash_seen = values, "unset"  # "unset" until called

    def burst_signals(self, images, flash=None):
        self.flash_seen = flash
        return BurstSignals(face_change=0.7, rigidity=0.3, flow_speed=0.4, landmark_motion=0.01, glare=0.01, **self.values)


class Scores:
    def __init__(self, value):
        self.value = value

    def score(self, image):
        from libs.ml_runtime import ModelScore

        return ModelScore(self.value, True, False)


class Parallax:
    def __init__(self, reading):
        self.reading = reading

    def measure(self, images):
        if isinstance(self.reading, Exception):
            raise self.reading
        return self.reading


def check(signals, parallax=None, value=0.75, flash=None):
    burst = BurstLivenessService(Scores(value), signals, parallax=parallax)
    return burst.check(LivenessInput(PICTURES[:4], flash=flash))


class TestBurstCheck:
    def test_the_flash_colours_reach_the_signals_only_when_asked_for(self):
        """@tc TC-API03-021-J07"""
        signals = RecordingSignals()
        check(signals)
        assert signals.flash_seen is None  # nothing passed (older signal parts without the argument keep working: the other burst tests use one)
        check(signals, flash=("red", "green", "blue", "yellow"))
        assert signals.flash_seen == ("red", "green", "blue", "yellow")

    def test_a_flat_nose_in_a_moving_face_is_refused_and_its_number_is_logged(self):
        """@tc TC-API03-021-J08"""
        verdict = check(RecordingSignals(), Parallax(ParallaxReading(0.005, 0.4)))
        assert verdict.is_live is False and verdict.code == "PLANAR_MOTION_SPOOF_DETECTED" and verdict.signals["parallax"] == 0.005

    def test_a_round_head_passes_and_a_face_that_hardly_moved_is_not_judged(self):
        """@tc TC-API03-021-J09"""
        assert check(RecordingSignals(), Parallax(ParallaxReading(0.09, 0.4))).is_live is True
        still = check(RecordingSignals(), Parallax(ParallaxReading(0.0, 0.02)))
        assert still.is_live is True and still.signals["parallax"] == -1.0

    def test_a_missing_face_or_a_failing_detector_leaves_it_unmeasured(self):
        """@tc TC-API03-021-J10"""
        assert check(RecordingSignals(), Parallax(None)).is_live is True
        assert check(RecordingSignals(), Parallax(ValueError("bad"))).is_live is True

    def test_a_dull_face_under_flash_is_refused_and_a_responding_one_passes(self):
        """@tc TC-API03-021-J11"""
        dull = check(RecordingSignals(flash_response=0.0, flash_measured=True), flash=("red", "green", "blue", "yellow"))
        assert dull.code == "SCREEN_GLARE_SPOOF_SUSPECTED" and dull.signals["flash_response"] == 0.0
        assert check(RecordingSignals(flash_response=0.03, flash_measured=True), flash=("red", "green", "blue", "yellow")).is_live is True

    def test_a_clear_score_is_never_refused_by_either_rule(self):
        """@tc TC-API03-021-J12"""
        assert check(RecordingSignals(flash_response=0.0, flash_measured=True), Parallax(ParallaxReading(0.0, 0.5)), value=0.95).is_live is True


class TestPlainIdNeverLooksLikeFlash:
    def test_a_plain_challenge_whose_token_starts_like_a_flash_id_gets_a_new_token(self):
        """@tc TC-API03-021-C05"""
        class Tokens:
            def __init__(self):
                self.queue = ["fl-looksflash" + "x" * 11, "plain" + "y" * 19]

            def new_token(self, nbytes=32):
                return self.queue.pop(0)

        clock = FakeClock()
        issued = ChallengeService(MemoryChallengeStore(clock), clock, tokens=Tokens()).issue("t1")
        assert issued.challenge_id.startswith("plain") and flash_sequence_for(issued.challenge_id) is None

    def test_a_flash_id_uses_only_the_characters_the_request_schema_allows(self):
        """@tc TC-API03-021-C06"""
        import re

        issued = service().issue("t1", with_flash=True)
        assert re.fullmatch(r"[A-Za-z0-9_-]{16,128}", issued.challenge_id)
