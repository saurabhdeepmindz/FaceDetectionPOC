"""
@file     config/test_common_passwords_file.py
@module   Session and credentials
@description
  Test of the bundled list of common passwords (format only).
  In plain words: the list is plain text, one lower case password per line, no blank lines and no repeats.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/config/test_common_passwords_file.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-05
"""
from pathlib import Path

FILE = Path(__file__).resolve().parent / "common_passwords.txt"


class TestCommonPasswordsFile:
    """
    @class TestCommonPasswordsFile
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-05
    In plain words: supporting tests, no TC id; the policy that reads the list is ST-SEC01-014-BE-04.
    """

    def test_one_lower_case_password_per_line_without_blanks_or_repeats(self):
        """
        @tc -
        @story US-SEC01-014
        """
        lines = FILE.read_text(encoding="utf-8").splitlines()
        assert lines, "the list is empty"
        assert all(line and line == line.strip() and line == line.lower() for line in lines)
        assert len(lines) == len(set(lines))
        assert lines == sorted(lines)
        assert all(len(line) <= 128 and " " not in line for line in lines)

    def test_the_list_holds_the_well_known_weak_ones(self):
        """
        @tc -
        @story US-SEC01-014
        """
        words = set(FILE.read_text(encoding="utf-8").splitlines())
        assert {"password", "123456", "qwerty", "letmein", "p@ssw0rd", "changeme12345", "iloveyou1234"} <= words

    def test_the_list_holds_longer_entries_that_pass_the_twelve_character_rule(self):
        """
        @tc -
        @story US-SEC01-014
        In plain words: the policy asks for 12 characters, so the list must also name common passwords of 12 or more.
        """
        words = FILE.read_text(encoding="utf-8").splitlines()
        assert sum(1 for word in words if len(word) >= 12) >= 100

    def test_the_list_holds_the_ten_thousand_most_common_passwords(self):
        """
        @tc -
        @story US-SEC01-014
        In plain words: the SecLists top 10,000 list (MIT licence; owner approved on 7 Dec 2026) plus the starter entries.
        """
        assert len(FILE.read_text(encoding="utf-8").splitlines()) >= 10000
