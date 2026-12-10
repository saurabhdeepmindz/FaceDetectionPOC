"""
@file     libs/accounts/enums/test_auth_event_enum.py
@module   Access control
@description
  Tests of AuthEvent.
  In plain words: the nine events exist once each and have plain lower-case names.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-006
@subtask  ST-LGN01-006-BE-02
@contract -
"""
from libs.accounts.enums.auth_event_enum import AuthEvent


class TestAuthEvent:
    def test_eighteen_events_with_unique_lower_case_names(self):
        """@tc TC-LGN01-006-S01"""
        values = [e.value for e in AuthEvent]
        assert len(values) == 18 == len(set(values)) and all(v == v.lower() and " " not in v for v in values)

    def test_the_events_of_the_lld_are_all_there(self):
        """@tc TC-LGN01-006-S02"""
        assert {e.name for e in AuthEvent} == {"SIGN_IN_OK", "SIGN_IN_FAILED", "LOCKED", "UNLOCKED", "DISABLED", "ENABLED", "INVITED", "INVITE_RESENT", "INVITE_CANCELLED", "ROLE_CHANGED", "REMOVED", "MFA_RESET", "RESET_REQUESTED", "RESET_APPROVED", "RESET_REFUSED", "PASSWORD_SET", "FACTOR_REGISTERED", "SIGNED_OUT"}
