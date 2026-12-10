"""
@file     scripts/test_make_test_pack.py
@module   Operations
@description
  Tests of the test-pack maker.
  In plain words: it finds case ids in test files only, filters by kind, and refuses a prefix with no case.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-023
@subtask  ST-LGN01-023-IN-02
@owasp   A09
"""
from scripts.make_test_pack import collect, main, render


def _tree(tmp_path):
    (tmp_path / "backend/libs/x").mkdir(parents=True)
    (tmp_path / "backend/libs/x/test_a.py").write_text('"""@tc TC-ABC01-001-S01"""\n"""@tc TC-ABC01-002-J01"""\n', encoding="utf-8")
    (tmp_path / "backend/libs/x/helper.py").write_text("TC-ABC01-003-S01", encoding="utf-8")
    (tmp_path / "frontend/tests/e2e").mkdir(parents=True)
    (tmp_path / "frontend/tests/e2e/a.spec.ts").write_text("// @tc TC-ABC01-001-S01\n// @tc TC-OTHER-001-S01", encoding="utf-8")


class TestMakeTestPack:
    def test_cases_are_found_in_test_files_only_and_filtered_by_kind(self, tmp_path):
        """@tc TC-LGN01-023-J01"""
        _tree(tmp_path)
        everything = collect("TC-ABC01-", "", tmp_path)
        assert sorted(everything) == ["TC-ABC01-001-S01", "TC-ABC01-002-J01"]
        assert sorted(everything["TC-ABC01-001-S01"]) == ["backend/libs/x/test_a.py", "frontend/tests/e2e/a.spec.ts"]
        assert sorted(collect("TC-ABC01-", "S", tmp_path)) == ["TC-ABC01-001-S01"]

    def test_the_table_names_the_kind_and_the_result(self, tmp_path):
        """@tc TC-LGN01-023-J02"""
        _tree(tmp_path)
        text = render("A pack", "TC-ABC01-", "S", "all passed", collect("TC-ABC01-", "S", tmp_path))
        assert "# A pack" in text and "Result: all passed." in text and "| TC-ABC01-001-S01 | security |" in text

    def test_a_prefix_with_no_case_is_refused(self, tmp_path, capsys):
        """@tc TC-LGN01-023-J03"""
        assert main(["x", "--title", "t", "--prefix", "TC-NONE99-", "--run", "r", "--out", str(tmp_path / "o.md")]) == 1
        assert "No case found" in capsys.readouterr().err
