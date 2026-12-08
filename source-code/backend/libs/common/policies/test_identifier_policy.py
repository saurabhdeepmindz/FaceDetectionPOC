"""
@file     libs/common/policies/test_identifier_policy.py
@module   Input validation
@description
  unit tests of IdentifierPolicy.
  In plain words: unit tests of IdentifierPolicy.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/policies/test_identifier_policy.py
@lld-synced v0.1
@status   built
@story    US-SEC01-005
@subtask  ST-SEC01-005-BE-03
"""

import pytest

from libs.common.policies.identifier_policy import IdentifierPolicy


class TestIdentifierPolicy:
    """
    @class TestIdentifierPolicy
    @story US-SEC01-005
    @subtask ST-SEC01-005-BE-03
    In plain words: the tests of the one format rule for identifiers in paths and bodies.
    """

    @pytest.mark.parametrize("value", ["a", "abc_DEF-123", "T-1", "0", "x" * 64, "_", "-"])
    def test_plain_identifiers_are_valid(self, value):
        """
        @tc -
        @story US-SEC01-005
        @ac AC-SEC01-005-01
        In plain words: letters, digits, underscore and hyphen up to 64 characters are accepted.
        """
        assert IdentifierPolicy().is_valid(value) is True
        assert IdentifierPolicy().require(value) == value

    @pytest.mark.parametrize(
        "value",
        ["", "x" * 65, "a b", "a/b", "a.b", "../x", "a;b", "a'b", "a\nb", "abc\n", "\u00e9", "\uff21", "a\x00", " a", "<s>"],
    )
    def test_anything_else_is_invalid(self, value):
        """
        @tc -
        @story US-SEC01-005
        @ac AC-SEC01-005-01
        In plain words: spaces, slashes, dots, quotes, line breaks, null bytes and non-ASCII letters are refused.
        """
        assert IdentifierPolicy().is_valid(value) is False
        with pytest.raises(ValueError):
            IdentifierPolicy().require(value)

    @pytest.mark.parametrize("value", [None, 5, b"abc", ["a"], True])
    def test_non_text_is_invalid(self, value):
        """
        @tc -
        @story US-SEC01-005
        @ac AC-SEC01-005-01
        In plain words: a value that is not text is never an identifier.
        """
        assert IdentifierPolicy().is_valid(value) is False
        with pytest.raises(ValueError):
            IdentifierPolicy().require(value)

    def test_refusal_message_does_not_echo_the_value(self):
        """
        @tc -
        @story US-SEC01-005
        @ac AC-SEC01-005-01
        In plain words: the refusal never repeats the hostile value, so it cannot land in a log or a page.
        """
        with pytest.raises(ValueError) as caught:
            IdentifierPolicy().require("evil\r\nX-Injected: 1")
        assert "evil" not in str(caught.value)
