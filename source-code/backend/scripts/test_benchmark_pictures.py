"""
@file     scripts/test_benchmark_pictures.py
@module   Accuracy and speed dashboard
@description
  Tests of the trial runner with fake model parts.
  In plain words: pairs of one person are genuine, pairs of two people impostor, attack pictures are scored on their own, a refused picture is only counted, and the file holds nothing but kind and score.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@lld-file docs/modules/TEN/lld/EPIC-TEN-10/LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.2.md
@pseudo-source none (R110)
@lld-synced v0.2
@status   built
@story    US-TEN10-015
@subtask  ST-TEN10-015-IN-02
"""
from types import SimpleNamespace

import pytest

from scripts.benchmark_pictures import MAX_PICTURES, main, score_folder, summary, write_scores
from scripts.evaluate import read_trials

VECTORS = {b"a1": (1.0, 0.0), b"a2": (0.9, 0.1), b"b1": (0.0, 1.0), b"b2": (0.1, 0.9), b"atk": (0.5, 0.5)}


class Decoder:
    def decode(self, data):
        if data == b"bad":
            raise ValueError("not a picture")
        return data


class Gate:
    def assess(self, images, profile):
        return SimpleNamespace(passed=images[0] != b"blurry")


class Embedder:
    def embed(self, image):
        return SimpleNamespace(vector=VECTORS[image])


class Live:
    def check(self, images, tier):
        return SimpleNamespace(score=0.2 if images[0] == b"atk" else 0.95)


PARTS = (Decoder(), Embedder(), Live(), Gate())


def make(tmp_path, extra=None):
    files = {"genuine/anna/1.jpg": b"a1", "genuine/anna/2.jpg": b"a2", "genuine/ben/1.jpg": b"b1", "genuine/ben/2.jpg": b"b2", "attacks/1.jpg": b"atk"}
    files.update(extra or {})
    for name, data in files.items():
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    return tmp_path


class TestScoreFolder:
    def test_pairs_of_one_person_are_genuine_and_of_two_people_impostor(self, tmp_path):
        """@tc TC-TEN10-015-P01"""
        report = score_folder(PARTS, make(tmp_path))
        kinds = [k for k, _ in report.rows]
        assert kinds.count("genuine") == 2 and kinds.count("impostor") == 4 and kinds.count("bona_fide") == 4 and kinds.count("attack") == 1
        assert report.people == 2 and report.scored == 5 and report.refused == 0

    def test_genuine_scores_are_high_impostor_low_and_the_attack_is_low(self, tmp_path):
        """@tc TC-TEN10-015-P02"""
        rows = score_folder(PARTS, make(tmp_path)).rows
        assert min(s for k, s in rows if k == "genuine") > 0.9 and max(s for k, s in rows if k == "impostor") < 0.3
        assert [s for k, s in rows if k == "attack"] == [0.2]

    def test_a_refused_or_unreadable_picture_is_counted_and_not_scored(self, tmp_path):
        """@tc TC-TEN10-015-P03"""
        report = score_folder(PARTS, make(tmp_path, {"genuine/anna/3.jpg": b"blurry", "genuine/ben/3.jpg": b"bad"}))
        assert report.refused == 2 and report.scored == 5

    def test_a_person_with_one_usable_picture_still_gives_impostor_pairs_but_no_genuine_pair(self, tmp_path):
        """@tc TC-TEN10-015-P04"""
        rows = score_folder(PARTS, make(tmp_path, {"genuine/ben/2.jpg": b"blurry"})).rows
        assert [k for k, _ in rows].count("genuine") == 1 and [k for k, _ in rows].count("impostor") == 2

    def test_no_folders_gives_no_rows_and_no_error(self, tmp_path):
        """@tc TC-TEN10-015-P05"""
        assert score_folder(PARTS, tmp_path).rows == []


class TestFile:
    def test_the_file_holds_only_kind_and_score_and_the_evaluation_command_reads_it(self, tmp_path):
        """@tc TC-TEN10-015-S01"""
        out = tmp_path / "scores.csv"
        write_scores(score_folder(PARTS, make(tmp_path / "pics")).rows, out)
        text = out.read_text(encoding="utf-8")
        assert text.splitlines()[0] == "kind,score" and "anna" not in text and ".jpg" not in text
        assert len(read_trials(out)) == 11

    def test_the_summary_has_counts_and_averages_only(self, tmp_path):
        """@tc TC-TEN10-015-S02"""
        text = summary(score_folder(PARTS, make(tmp_path)))
        assert "5 pictures scored" in text and "Average genuine" in text and "anna" not in text

    def test_a_missing_folder_is_refused_before_any_model_is_loaded(self, tmp_path):
        """@tc TC-TEN10-015-S03"""
        assert main(["x", "--pictures", str(tmp_path / "none"), "--out", str(tmp_path / "o.csv")]) == 2

    def test_the_picture_limit_is_set(self):
        assert MAX_PICTURES == 5000
