"""
@file     libs/accounts/enums/test_reset_request_enum.py
@module   Accounts
@description
  Tests of the reset request enums.
  In plain words: the values and the link purposes are the ones the table and the links hold.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-010
@subtask  ST-LGN01-010-BE-06
"""
from libs.accounts.enums.reset_request_enum import ResetKind, ResetState


class TestResetRequestEnums:
    def test_kinds_and_their_link_purposes(self):
        """@tc TC-LGN01-010-J01"""
        assert [(k.value, k.link_purpose) for k in ResetKind] == [("password", "reset"), ("second_factor", "mfa_reset"), ("both", "both")]

    def test_states(self):
        """@tc TC-LGN01-010-J02"""
        assert [s.value for s in ResetState] == ["pending", "approved", "replaced", "expired"]
