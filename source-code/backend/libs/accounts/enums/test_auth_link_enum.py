"""
@file     libs/accounts/enums/test_auth_link_enum.py
@module   Session and credentials
@description
  Tests of the link enums.
  In plain words: values, state order, and the match with the stored purposes.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-007
@subtask  ST-LGN01-007-BE-09
"""
from datetime import UTC, datetime, timedelta
from types import SimpleNamespace

from libs.accounts.enums.auth_link_enum import AuthLinkPurpose, AuthLinkState
from libs.accounts.models.invitation_link_model import INVITATION, PURPOSES, RESET

NOW = datetime(2026, 12, 7, 10, tzinfo=UTC)


def link(used=None, cancelled=None, expires=NOW + timedelta(days=1)):
    return SimpleNamespace(used_at=used, cancelled_at=cancelled, expires_at=expires)


class TestAuthLinkEnums:
    def test_the_stored_purposes_are_purposes_of_the_enum(self):
        """@tc TC-LGN01-007-J01"""
        assert set(PURPOSES) <= {p.value for p in AuthLinkPurpose}
        assert AuthLinkPurpose.INVITATION.value == INVITATION and AuthLinkPurpose.PASSWORD_RESET.value == RESET

    def test_the_other_two_purposes_fit_the_column(self):
        """@tc TC-LGN01-007-P01"""
        assert {p.name for p in AuthLinkPurpose} == {"INVITATION", "PASSWORD_RESET", "SECOND_FACTOR_RESET", "BOTH"}
        assert all(len(p.value) <= 16 for p in AuthLinkPurpose)

    def test_state_is_open_for_a_fresh_link(self):
        """@tc TC-LGN01-007-J02"""
        assert AuthLinkState.of(link(), NOW) is AuthLinkState.OPEN

    def test_used_wins_over_cancelled_and_expired(self):
        """@tc TC-LGN01-007-P02"""
        assert AuthLinkState.of(link(used=NOW, cancelled=NOW, expires=NOW - timedelta(days=1)), NOW) is AuthLinkState.USED
        assert AuthLinkState.of(link(cancelled=NOW, expires=NOW - timedelta(days=1)), NOW) is AuthLinkState.CANCELLED

    def test_a_link_is_expired_at_its_expiry_time_and_after(self):
        """@tc TC-LGN01-007-P02"""
        assert AuthLinkState.of(link(expires=NOW), NOW) is AuthLinkState.EXPIRED
        assert AuthLinkState.of(link(expires=NOW - timedelta(seconds=1)), NOW) is AuthLinkState.EXPIRED
        assert AuthLinkState.of(link(expires=NOW + timedelta(seconds=1)), NOW) is AuthLinkState.OPEN
