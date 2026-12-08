"""
@file     libs/api_keys/policies/test_key_status_policy.py
@module   Input handling
@description
  Tests of KeyStatusPolicy.
  In plain words: checks that a key can be revoked once and nothing else.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/api_keys/policies/test_key_status_policy.py
@lld-synced v0.1
@status   built
@story    US-SEC01-009
@subtask  ST-SEC01-009-BE-03
"""
import pytest

from libs.api_keys.policies.key_status_policy import KeyStatusPolicy
from libs.common import ConflictException


class TestKeyStatusPolicy:
    """
    @class TestKeyStatusPolicy
    @story US-SEC01-009
    @subtask ST-SEC01-009-BE-03
    In plain words: the tests of this piece.
    """

    def test_active_to_revoked_is_allowed(self):
        """
        @tc -
        @story US-SEC01-009
        In plain words: revoking an active key is accepted.
        """
        assert KeyStatusPolicy().assert_allowed("active", "revoked") is None

    @pytest.mark.parametrize(
        ("current", "target"),
        [("revoked", "active"), ("active", "active"), ("revoked", "revoked"), ("active", "deleted"), ("", "revoked")],
    )
    def test_other_moves_are_refused(self, current, target):
        """
        @tc -
        @story US-SEC01-009
        In plain words: a revoked key never comes back, and unknown statuses are refused with a conflict.
        """
        with pytest.raises(ConflictException):
            KeyStatusPolicy().assert_allowed(current, target)

    def test_table_holds_only_one_move(self):
        """
        @tc -
        @story US-SEC01-009
        In plain words: the table has the single move active to revoked.
        """
        assert KeyStatusPolicy.TRANSITIONS == {("active", "revoked")}
