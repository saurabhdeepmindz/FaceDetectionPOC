"""
@file     libs/accounts/policies/test_approver_rule_policy.py
@module   Accounts
@description
  Tests of rule L-D3.
  In plain words: every pair of roles, the tenant match, and approving for oneself.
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
import itertools
import uuid

from libs.accounts.policies.approver_rule_policy import ApproverRulePolicy

P = ApproverRulePolicy()
T1, T2 = uuid.uuid4(), uuid.uuid4()
SUPER, SUPPORT, ADMIN, VIEWER = 10001, 10002, 20001, 20002


def ok(a_role, a_tenant, t_role, t_tenant, same=False):
    a, t = uuid.uuid4(), uuid.uuid4()
    return P.may_manage(a_role, a_tenant, a, t_role, t_tenant, a if same else t)


class TestApproverRulePolicy:
    def test_tenant_admin_approves_a_viewer_of_the_same_tenant_only(self):
        """@tc TC-LGN01-011-S01"""
        assert ok(ADMIN, T1, VIEWER, T1) and not ok(ADMIN, T1, VIEWER, T2) and not ok(ADMIN, None, VIEWER, None)

    def test_super_admin_approves_a_tenant_admin_and_a_platform_user(self):
        """@tc TC-LGN01-011-S01"""
        assert ok(SUPER, None, ADMIN, T1) and ok(SUPER, None, SUPER, None) and ok(SUPER, None, SUPPORT, None)

    def test_nobody_else_approves(self):
        """@tc TC-LGN01-011-S02"""
        allowed = {(ADMIN, VIEWER), (SUPER, ADMIN), (SUPER, SUPER), (SUPER, SUPPORT)}
        for a, t in itertools.product((SUPER, SUPPORT, ADMIN, VIEWER), repeat=2):
            if (a, t) not in allowed:
                assert not ok(a, T1, t, T1), (a, t)

    def test_nobody_approves_for_themselves(self):
        """@tc TC-LGN01-011-S02"""
        assert not ok(SUPER, None, SUPER, None, same=True)

    def test_odd_values_are_no(self):
        """@tc TC-LGN01-011-S02"""
        uid = uuid.uuid4()
        assert not P.may_manage("x", None, uid, ADMIN, T1, uuid.uuid4())
        assert not P.may_manage(SUPER, None, None, ADMIN, T1, uid)
        assert not P.may_manage(99999, None, uid, ADMIN, T1, uuid.uuid4())

    def test_role_codes_as_text_are_read(self):
        """@tc TC-LGN01-011-S01"""
        assert P.may_manage("10001", None, uuid.uuid4(), "20001", T1, uuid.uuid4())

    def test_who_approves_for_a_role(self):
        """@tc TC-LGN01-011-J01"""
        assert [P.approver_kind_for(r) for r in (VIEWER, ADMIN, SUPER, SUPPORT, 7)] == ["tenant_admin", "super_admin", "super_admin", "super_admin", None]
