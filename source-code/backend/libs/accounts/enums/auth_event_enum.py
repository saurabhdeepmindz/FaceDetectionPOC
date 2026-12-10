"""
@file     libs/accounts/enums/auth_event_enum.py
@module   Access control
@description
  AuthEvent: the sign-in events that are recorded.
  In plain words: nine event names, so the audit and the failed-sign-in alert use one list.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/enums/auth_event_enum.py
@lld-synced v0.1
@status   built
@story    US-LGN01-006
@subtask  ST-LGN01-006-BE-02
@contract -
"""
from enum import StrEnum


class AuthEvent(StrEnum):
    """
    @class AuthEvent
    @story US-LGN01-006
    @subtask ST-LGN01-006-BE-02
    @owasp A09 AC-SEC-LGN-01-08
    In plain words: SIGN_IN_OK, SIGN_IN_FAILED, LOCKED, UNLOCKED, DISABLED, ENABLED, INVITED, INVITE_RESENT, INVITE_CANCELLED, ROLE_CHANGED, REMOVED, MFA_RESET, RESET_REQUESTED, RESET_APPROVED, RESET_REFUSED, PASSWORD_SET, FACTOR_REGISTERED, SIGNED_OUT.
    @dependencies none
    Class RTM: US-LGN01-006 | ST-LGN01-006-BE-02 | no contract | A09 AC-SEC-LGN-01-08
    """

    SIGN_IN_OK = "sign_in_ok"
    SIGN_IN_FAILED = "sign_in_failed"
    LOCKED = "locked"
    UNLOCKED = "unlocked"
    DISABLED = "disabled"
    ENABLED = "enabled"
    INVITED = "invited"
    INVITE_RESENT = "invite_resent"
    INVITE_CANCELLED = "invite_cancelled"
    ROLE_CHANGED = "role_changed"
    REMOVED = "removed"
    MFA_RESET = "mfa_reset"
    RESET_REQUESTED = "reset_requested"
    RESET_APPROVED = "reset_approved"
    RESET_REFUSED = "reset_refused"
    PASSWORD_SET = "password_set"
    FACTOR_REGISTERED = "factor_registered"
    SIGNED_OUT = "signed_out"
