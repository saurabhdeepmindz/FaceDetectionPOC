"""
@file     libs/accounts/policies/test_password_policy.py
@module   Session and credentials
@description
  Unit tests of PasswordPolicy and CommonPasswordPolicy; TC-SEC01-014-S02 (length, name, last 5) and TC-SEC01-014-S03 (common list).
  In plain words: a new password must be 12 characters or more, not the user name, not one of the last 5, and not on the common list; the refusal says which rule.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/policies/test_password_policy.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-04
"""
import pytest

from config.security_settings import SecuritySettings
from libs.accounts.policies.common_password_policy import CommonPasswordPolicy
from libs.accounts.policies.password_policy import HISTORY_SIZE, MIN_LENGTH, PasswordPolicy
from libs.accounts.services.password_hash_service import PasswordHashService
from libs.common import InvalidRequestException

FAST = SecuritySettings(environment="test", password_hash_time_cost=1, password_hash_memory_kib=8, password_hash_parallelism=1)
HASHER = PasswordHashService(FAST)
GOOD = "violet-Lantern-47-river"
USER = "asha.rao@example.test"


def _rules(exc: InvalidRequestException) -> list[str]:
    return [i["rule"] for i in exc.issues]


def _refused(policy, password, history=(), username=USER):
    with pytest.raises(InvalidRequestException) as caught:
        policy.check(password, list(history), username)
    return caught.value


class TestPasswordPolicy:
    """
    @class TestPasswordPolicy
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-04
    @owasp A07 AC-SEC-PLT-37
    In plain words: the unit tests of the password rules (the security-suite cases are TC-SEC01-014-S02 and S03).
    """

    def test_tc_sec01_014_s02(self):
        """
        @tc TC-SEC01-014-S02
        @story US-SEC01-014
        @ac AC-SEC01-014-02
        In plain words: shorter than 12 is refused; a repeat of any of the last 5 is refused; a fresh long one is accepted.
        """
        policy = PasswordPolicy(HASHER)
        assert (MIN_LENGTH, HISTORY_SIZE) == (12, 5)
        assert _rules(_refused(policy, "Short-1-pw")) == ["min_length_12"]
        assert _rules(_refused(policy, "x" * 11)) == ["min_length_12"]
        policy.check("x9" * 6, [], USER)  # exactly 12 characters is enough
        past = [HASHER.hash(f"earlier-Phrase-number-{n}") for n in range(HISTORY_SIZE)]
        for n in range(HISTORY_SIZE):
            assert _rules(_refused(policy, f"earlier-Phrase-number-{n}", past)) == ["not_one_of_last_5"]
        policy.check(GOOD, past, USER)

    def test_tc_sec01_014_s03(self):
        """
        @tc TC-SEC01-014-S03
        @story US-SEC01-014
        @ac AC-SEC01-014-03
        In plain words: a password on the common list is refused with the standard error and a sentence that states the rule.
        """
        policy = PasswordPolicy(HASHER)
        for word in ("password1234", "Password1234", "PASSWORD1234", "qwertyuiop12"):
            assert policy.is_common(word), word
            error = _refused(policy, word)
            assert error.code == "INVALID_REQUEST" and error.http_status == 400
            assert _rules(error) == ["common_password"]
            assert "common" in error.hint.lower()
        assert not policy.is_common(GOOD)

    def test_the_user_name_is_refused_in_any_letter_case(self):
        """
        @tc -
        @story US-SEC01-014
        """
        policy = PasswordPolicy(HASHER)
        assert _rules(_refused(policy, USER)) == ["not_the_user_name"]
        assert _rules(_refused(policy, USER.upper())) == ["not_the_user_name"]
        assert _rules(_refused(policy, "  " + USER + " ")) == ["not_the_user_name"]
        policy.check(USER + "-extra-words-7", [], USER)

    def test_the_sixth_oldest_hash_is_not_checked(self):
        """
        @tc -
        @story US-SEC01-014
        In plain words: only the last five count; an older one may be used again.
        """
        policy = PasswordPolicy(HASHER)
        history = [HASHER.hash(f"history-Phrase-{n}") for n in range(HISTORY_SIZE + 1)]
        policy.check(f"history-Phrase-{HISTORY_SIZE}", history, USER)
        assert _rules(_refused(policy, "history-Phrase-0", history)) == ["not_one_of_last_5"]

    def test_the_refusal_names_the_rule_and_never_holds_the_password_or_a_hash(self):
        """
        @tc -
        @story US-SEC01-014
        """
        policy = PasswordPolicy(HASHER)
        past = [HASHER.hash("remembered-Phrase-99")]
        for password, history in (("tiny", []), ("remembered-Phrase-99", past), ("password1234", [])):
            error = _refused(policy, password, history)
            text = repr(error.__dict__) + str(error) + (error.hint or "")
            assert password not in text and past[0] not in text
            assert error.issues and error.issues[0]["field"] == "password"

    @pytest.mark.parametrize("bad", [None, 12345678901234, b"a-long-bytes-text", ["a-long-list-value"], "", "x" * 1025])
    def test_a_value_that_is_not_a_usable_text_is_refused_not_crashed(self, bad):
        """
        @tc -
        @story US-SEC01-014
        """
        assert _refused(PasswordPolicy(HASHER), bad).code == "INVALID_REQUEST"

    def test_a_very_long_text_is_refused_with_its_own_rule(self):
        """
        @tc -
        @story US-SEC01-014
        """
        assert _rules(_refused(PasswordPolicy(HASHER), "x" * 1025)) == ["max_length_1024"]

    def test_a_damaged_history_hash_does_not_let_a_password_through_or_crash(self):
        """
        @tc -
        @story US-SEC01-014
        In plain words: a bad stored value counts as "not a match"; the other rules still apply.
        """
        policy = PasswordPolicy(HASHER)
        policy.check(GOOD, ["not-a-hash", "", None], USER)
        assert _rules(_refused(policy, "short", ["not-a-hash"])) == ["min_length_12"]


class TestCommonPasswordPolicy:
    """
    @class TestCommonPasswordPolicy
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-04
    @owasp A07 AC-SEC-PLT-41
    In plain words: the unit tests of the common-password list reader.
    """

    def test_the_bundled_list_is_loaded_and_matches_without_regard_to_case(self):
        """
        @tc -
        @story US-SEC01-014
        """
        policy = CommonPasswordPolicy()
        assert policy.size() >= 10000
        assert policy.is_common("password1234") and policy.is_common("PassWord1234")
        assert not policy.is_common(GOOD)

    def test_a_given_list_replaces_the_bundled_one(self):
        """
        @tc -
        @story US-SEC01-014
        """
        policy = CommonPasswordPolicy(["Alpha-Beta-Gamma", " delta "])
        assert policy.is_common("alpha-beta-gamma") and policy.is_common("DELTA")
        assert not policy.is_common("password1234") and policy.size() == 2

    @pytest.mark.parametrize("bad", [None, 5, b"x", "", " "])
    def test_a_value_that_is_not_text_is_not_common_and_does_not_crash(self, bad):
        """
        @tc -
        @story US-SEC01-014
        """
        assert CommonPasswordPolicy(["abc"]).is_common(bad) is False

    def test_a_missing_list_file_stops_the_policy_instead_of_allowing_everything(self, tmp_path):
        """
        @tc -
        @story US-SEC01-014
        In plain words: a missing list is an error at start, never a silent empty list that accepts any password.
        """
        with pytest.raises(FileNotFoundError):
            CommonPasswordPolicy.from_file(tmp_path / "missing.txt")
        empty = tmp_path / "empty.txt"
        empty.write_text("", encoding="utf-8")
        with pytest.raises(ValueError):
            CommonPasswordPolicy.from_file(empty)

    def test_a_letter_and_a_digit_are_needed(self):
        """
        @tc TC-LGN01-008-S01
        @story US-LGN01-008
        In plain words: twelve letters alone, or twelve digits alone, are refused naming the rule; one of each is accepted.
        """
        policy = PasswordPolicy(HASHER)
        assert _rules(_refused(policy, "qzxwvutsrpon")) == ["needs_letter_and_digit"]
        assert _rules(_refused(policy, "739405182647")) == ["needs_letter_and_digit"]
        policy.check("qzxwvutsrpo7", [], USER)
