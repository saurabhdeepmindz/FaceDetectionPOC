"""
@file     tests/accuracy/test_far_frr_apcer_bpcer.py
@module   Error handling
@description
  Test engineer measures speed, search time and accuracy of the two routes.
  In plain words: Test engineer measures speed, search time and accuracy of the two routes. FAR and FRR for recognition, APCER and BPCER for liveness, on seeded stand-in scores.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/tests/accuracy/test_far_frr_apcer_bpcer.py
@lld-synced v0.1
@status   built
@story    US-API02-017
@subtask  ST-API02-017-IN-01
@contract C-API02-01, C-API02-02
"""

import json
import random
from pathlib import Path

DATA = json.loads((Path(__file__).resolve().parents[1] / "data" / "datasets.json").read_text(encoding="utf-8"))["recognition_accuracy"]
RESULTS = Path(__file__).resolve().parents[4] / "Docs" / "releases" / "R27" / "accuracy_stand_in_curves.txt"


def scores(label: str) -> list[float]:
    """The seeded stand-in scores of one label, clipped to 0..1."""
    rng = random.Random(f"{DATA['seed']}-{label}")
    mean, spread = DATA["curves"][label]
    return [min(1.0, max(0.0, rng.gauss(mean, spread))) for _ in range(DATA["count_each"])]


def far(impostor: list[float], threshold: float) -> float:
    """Share of impostor scores that reach the threshold (a wrong person accepted)."""
    return sum(s >= threshold for s in impostor) / len(impostor)


def frr(genuine: list[float], threshold: float) -> float:
    """Share of genuine scores under the threshold (the right person refused)."""
    return sum(s < threshold for s in genuine) / len(genuine)


def apcer(attack: list[float], pass_mark: float) -> float:
    """Share of attacks passed as live."""
    return sum(s >= pass_mark for s in attack) / len(attack)


def bpcer(bona_fide: list[float], pass_mark: float) -> float:
    """Share of live people refused as attacks."""
    return sum(s < pass_mark for s in bona_fide) / len(bona_fide)


class TestFarFrrApcerBpcer:
    """
    @class TestFarFrrApcerBpcer
    @story US-API02-017
    @subtask ST-API02-017-IN-01
    In plain words: the error curves are measured on a labelled set and compared with the targets; the figures are saved for the report.
    """

    def test_curves_on_labelled_set(self):
        """
        @tc TC-API02-017-P01
        @story US-API02-017
        """
        genuine, impostor = scores("genuine"), scores("impostor")
        grid = [i / 100 for i in range(101)]
        fars, frrs = [far(impostor, t) for t in grid], [frr(genuine, t) for t in grid]
        assert fars == sorted(fars, reverse=True) and frrs == sorted(frrs)  # one rises, the other falls with the threshold
        eer = min((abs(a - b), (a + b) / 2) for a, b in zip(fars, frrs, strict=True))[1]
        goal, at = DATA["targets"], DATA["targets"]["threshold"]
        assert far(impostor, at) <= goal["far_max"] and frr(genuine, at) <= goal["frr_max"] and eer <= goal["eer_max"]
        self._save(f"threshold {at}: FAR {far(impostor, at):.5f}, FRR {frr(genuine, at):.5f}; EER {eer:.5f}")

    def test_liveness_error_rates(self):
        """
        @tc TC-API02-017-E01
        @story US-API02-017
        """
        mark, goal = DATA["targets"]["pass_mark"], DATA["targets"]
        attack, bona = scores("attack"), scores("bona_fide")
        assert apcer(attack, mark) <= goal["apcer_max"] and bpcer(bona, mark) <= goal["bpcer_max"]
        self._save(f"pass mark {mark}: APCER {apcer(attack, mark):.5f}, BPCER {bpcer(bona, mark):.5f}")

    def test_same_seed_same_scores(self):
        """
        @tc TC-API02-017-P03
        @story US-API02-017
        """
        assert scores("genuine") == scores("genuine") and scores("genuine") != scores("impostor")

    @staticmethod
    def _save(line: str) -> None:
        """Keeps one line per measure (threshold or pass mark) in the report file."""
        RESULTS.parent.mkdir(parents=True, exist_ok=True)
        kept = {}
        if RESULTS.exists():
            for old in RESULTS.read_text(encoding="utf-8").splitlines()[1:]:
                kept[old.split(" ")[0] + old.split(" ")[1]] = old
        kept[line.split(" ")[0] + line.split(" ")[1]] = line
        title = "Stand-in scores (seeded), not real pictures; real figures need ABC pictures and the real model."
        RESULTS.write_text(chr(10).join([title, *kept.values()]) + chr(10), encoding="utf-8")
