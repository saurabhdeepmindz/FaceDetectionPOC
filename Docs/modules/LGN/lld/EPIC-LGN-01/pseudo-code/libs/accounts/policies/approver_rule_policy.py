"""
@file     libs/accounts/policies/approver_rule_policy.py
@module   Input handling
@description
  Account is locked after five wrong attempts and unlocked only by an administrator.
  In plain words: Account is locked after five wrong attempts and unlocked only by an administrator. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/policies/approver_rule_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-003
@subtask  ST-LGN01-003-BE-03
@contract C-LGN01-03, C-LGN01-11
"""

class ApproverRulePolicy:
    """
    @class ApproverRulePolicy
    @story US-LGN01-003
    @subtask ST-LGN01-003-BE-03
    @contract C-LGN01-03, C-LGN01-11
    @owasp A01 AC-SEC-LGN-01-10
    In plain words: Account is locked after five wrong attempts and unlocked only by an administrator.
    @dependencies none
    Class RTM: US-LGN01-003 | ST-LGN01-003-BE-03 | C-LGN01-03, C-LGN01-11 | A01 AC-SEC-LGN-01-10
    """

    def may_manage(self):
        """
        @method ApproverRulePolicy.may_manage
        @story US-LGN01-003
        """
        # TODO: The same rule decides who may unlock an account; a caller of another tenant, View-only Support and a Tenant Viewer get 403 and an audit entry
        raise NotImplementedError

    def approver_kind_for(self):
        """
        @method ApproverRulePolicy.approver_kind_for
        @story US-LGN01-003
        """
        # TODO: The same rule decides who may unlock an account; a caller of another tenant, View-only Support and a Tenant Viewer get 403 and an audit entry
        raise NotImplementedError

