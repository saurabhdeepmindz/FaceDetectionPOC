"""
@file     libs/audit/enums/audit_action_enum.py
@module   Audit and logging
@description
  The kinds of event the audit log records.
  In plain words: the closed list of action names; nothing else may be written as an action.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/audit/enums/audit_action_enum.py
@lld-synced v0.1
@status   built
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-01
"""
from enum import StrEnum


class AuditAction(StrEnum):
    """
    @class AuditAction
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-01
    In plain words: members (sign-in, refusal, lock, unlock, role change, key create or revoke, admin action).
    @dependencies none
    Class RTM: US-SEC01-018 | ST-SEC01-018-BE-01 | no contract
    """

    SIGN_IN = "sign_in"
    REFUSAL = "refusal"
    LOCK = "lock"
    UNLOCK = "unlock"
    ROLE_CHANGE = "role_change"
    KEY_CREATE = "key_create"
    KEY_REVOKE = "key_revoke"
    ADMIN_ACTION = "admin_action"
