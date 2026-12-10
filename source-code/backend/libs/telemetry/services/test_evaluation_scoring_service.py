"""
@file     libs/telemetry/services/test_evaluation_scoring_service.py
@module   Accuracy and speed dashboard
@description
  Tests of the evaluation scoring (FAR, FRR, APCER, BPCER, curves, digest).
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN10-006
@subtask  ST-TEN10-006-IN-09
@owasp   A04 A08 A09
"""
import pytest

from libs.telemetry import EvaluationScoringService, Trial

S = EvaluationScoringService()


def trials(kind, scores):
    return [Trial(kind, s) for s in scores]


class TestScoring:
    def test_far_and_frr_at_the_threshold_with_the_threshold_curve(self):
        """@tc TC-TEN10-006-P01"""
        t = trials("genuine", [0.9, 0.8, 0.4, 0.95]) + trials("impostor", [0.1, 0.55, 0.2, 0.3])
        got = S.score(t, 0.5, 0.5)
        assert got.counts == {"genuine": 4, "impostor": 4, "attack": 0, "bona_fide": 0}
        assert got.results == {"far": 25.0, "frr": 25.0}
        assert len(got.points) == 19 and {p[0] for p in got.points} == {"threshold"}
        assert next(p for p in got.points if p[1] == 0.05) == ("threshold", 0.05, 100.0, 0.0)

    def test_apcer_and_bpcer_with_the_spoof_curve(self):
        """@tc TC-TEN10-006-P02"""
        t = trials("attack", [0.2, 0.6, 0.1, 0.3]) + trials("bona_fide", [0.9, 0.4, 0.8, 0.7])
        got = S.score(t, 0.5, 0.5)
        assert got.results == {"apcer": 25.0, "bpcer": 25.0} and {p[0] for p in got.points} == {"spoof"}

    def test_both_kinds_of_run_in_one_set(self):
        t = trials("genuine", [0.9]) + trials("impostor", [0.1]) + trials("attack", [0.1]) + trials("bona_fide", [0.9])
        got = S.score(t, 0.5, 0.5)
        assert set(got.results) == {"far", "frr", "apcer", "bpcer"} and len(got.points) == 38

    @pytest.mark.parametrize("bad", [[Trial("genuine", 0.9)], [Trial("genuine", 0.9), Trial("attack", 0.1)], []])
    def test_a_set_with_no_pair_is_refused(self, bad):
        with pytest.raises(ValueError):
            S.score(bad, 0.5, 0.5)

    def test_an_unknown_kind_a_score_outside_zero_to_one_and_a_bad_threshold_are_refused(self):
        ok = trials("genuine", [0.9]) + trials("impostor", [0.1])
        for bad in ([Trial("selfie", 0.5), *ok], [Trial("genuine", 1.5), *ok]):
            with pytest.raises(ValueError):
                S.score(bad, 0.5, 0.5)
        for th in (0.0, 1.0, -1):
            with pytest.raises(ValueError):
                S.score(ok, th, 0.5)

    def test_the_digest_changes_when_anything_stored_changes(self):
        a = S.digest("set", "m1", {"genuine": 1}, {"far": 1.0}, [("threshold", 0.5, 1.0, 2.0)])
        assert a == S.digest("set", "m1", {"genuine": 1}, {"far": 1.0}, [("threshold", 0.5, 1.0, 2.0)])
        assert a != S.digest("set", "m1", {"genuine": 1}, {"far": 1.1}, [("threshold", 0.5, 1.0, 2.0)]) and len(a) == 64
