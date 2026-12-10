"""
@file     scripts/test_evaluate.py
@module   Accuracy and speed dashboard
@description
  Tests of the evaluation command's file reader and its arguments.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN10-006
@subtask  ST-TEN10-006-IN-11
@owasp   A04 A08 A09
"""
import pytest

from scripts.evaluate import MAX_ROWS, main, read_trials


class TestReadTrials:
    def test_reads_kind_and_score(self, tmp_path):
        """@tc TC-TEN10-006-P01"""
        f = tmp_path / "s.csv"
        f.write_text("kind,score\ngenuine,0.9\nimpostor,0.1\n", encoding="utf-8")
        assert [(t.kind, t.score) for t in read_trials(f)] == [("genuine", 0.9), ("impostor", 0.1)]

    @pytest.mark.parametrize("text", ["kind,score,path\ngenuine,0.9,a.jpg\n", "kind\ngenuine\n", "kind,score\ngenuine,high\n", ""])
    def test_any_other_column_or_a_bad_number_is_refused(self, tmp_path, text):
        """@tc TC-TEN10-006-S01"""
        f = tmp_path / "s.csv"
        f.write_text(text, encoding="utf-8")
        with pytest.raises(ValueError):
            read_trials(f)

    def test_the_row_limit_is_set(self):
        assert MAX_ROWS == 1_000_000


class TestMain:
    def test_without_the_owner_url_it_stops_with_code_2(self, monkeypatch, capsys):
        monkeypatch.delenv("EVALUATION_DATABASE_URL", raising=False)
        assert main(["evaluate", "--tenant", "t", "--scores", "s", "--dataset", "d", "--model-version", "m", "--operator", "o"]) == 2
        assert "EVALUATION_DATABASE_URL" in capsys.readouterr().err
