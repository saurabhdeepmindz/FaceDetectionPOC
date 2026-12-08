"""
@file     libs/accounts/policies/approver_rule_policy.py
@module   Accounts
@description
  Rule L-D3: who may decide a reset for whom.
  In plain words: a same-tenant Administrator approves for a tenant viewer, a Platform Super Administrator approves for a tenant Administrator and for a platform user (another Super Administrator, never the person themselves); anything else is no.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-011
@subtask  ST-LGN01-011-BE-03
@contract C-LGN01-11
@owasp   A01 AC-SEC-LGN-01-10
"""
from typing import Any

from libs.common import RoleCode

SUPER, SUPPORT, TENANT_ADMIN, VIEWER = (int(RoleCode.PLATFORM_SUPER_ADMIN), int(RoleCode.PLATFORM_SUPPORT), int(RoleCode.TENANT_ADMIN), int(RoleCode.VIEWER))


class ApproverRulePolicy:
    """
    @class ApproverRulePolicy
    @story US-LGN01-011
    @subtask ST-LGN01-011-BE-03
    @contract C-LGN01-11
    @owasp A01 AC-SEC-LGN-01-10
    In plain words: `may_manage` answers one question from the facts of the two people (role, tenant, id); `approver_kind_for` names who approves for a role.
    Unknown roles, a missing tenant and approving for oneself are all no.
    @dependencies RoleCode
    Class RTM: US-LGN01-011 | ST-LGN01-011-BE-03 | C-LGN01-11 | A01 AC-SEC-LGN-01-10
    """

    def may_manage(self, approver_role: Any, approver_tenant: Any, approver_id: Any, target_role: Any, target_tenant: Any, target_id: Any) -> bool:
        """True when the approver is the one rule L-D3 names for the target."""
        a, t = self._code(approver_role), self._code(target_role)
        if a is None or t is None or approver_id is None or target_id is None or str(approver_id) == str(target_id):
            return False
        if t == VIEWER:
            return a == TENANT_ADMIN and approver_tenant is not None and str(approver_tenant) == str(target_tenant)
        if t == TENANT_ADMIN:
            return a == SUPER
        return t in (SUPER, SUPPORT) and a == SUPER

    def approver_kind_for(self, target_role: Any) -> str | None:
        """`tenant_admin` for a tenant viewer, `super_admin` for the rest, None for an unknown role."""
        t = self._code(target_role)
        if t is None:
            return None
        return "tenant_admin" if t == VIEWER else "super_admin"

    @staticmethod
    def _code(value: Any) -> int | None:
        try:
            code = int(value)
        except (TypeError, ValueError):
            return None
        return code if code in (SUPER, SUPPORT, TENANT_ADMIN, VIEWER) else None
