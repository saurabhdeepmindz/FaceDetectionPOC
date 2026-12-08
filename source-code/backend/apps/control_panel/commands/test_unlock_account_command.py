"""
@file     apps/control_panel/commands/test_unlock_account_command.py
@module   Session and credentials
@description
  Unit tests of the host-side unlock command.
  In plain words: only the sole super admin is unlocked, the unlock is audited, nothing else changes.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/control_panel/commands/test_unlock_account_command.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-09
"""
import asyncio
import uuid
from types import SimpleNamespace

import pytest

from apps.control_panel.commands.unlock_account_command import UnlockAccountCommand
from libs.audit import AuditAction
from libs.common import RoleCode

ADMIN_ID = uuid.UUID("33333333-3333-3333-3333-333333333333")


class FakeUsers:
    def __init__(self, user=None):
        self.user, self.reset, self.asked = user, [], []

    async def get_by_username(self, username):
        self.asked.append(username)
        return self.user

    async def reset_failures(self, user_id):
        self.reset.append(user_id)


class FakeUow:
    def __init__(self, error=None):
        self.scopes, self.error = [], error

    async def run(self, scope, steps):
        self.scopes.append(scope)
        if self.error:
            raise self.error
        for step in steps:
            await step()


class FakeAudit:
    def __init__(self, error=None):
        self.rows, self.error = [], error

    async def record(self, **row):
        if self.error:
            raise self.error
        self.rows.append(row)


def _user(role=RoleCode.PLATFORM_SUPER_ADMIN, tenant=None):
    return SimpleNamespace(id=ADMIN_ID, role_code=str(int(role)), tenant_id=tenant)


def _run(users, audit=None, uow=None, name="root"):
    audit, uow = audit or FakeAudit(), uow or FakeUow()
    return asyncio.run(UnlockAccountCommand(users, audit, uow).run(name)), audit, uow


class TestUnlockAccountCommand:
    """
    @class TestUnlockAccountCommand
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-09
    In plain words: the tests of this piece (supporting, no TC id).
    """

    def test_the_super_admin_is_unlocked_and_audited(self):
        """
        @tc -
        @story US-SEC01-014
        """
        users = FakeUsers(_user())
        result, audit, uow = _run(users)
        assert result == "unlocked" and users.reset == [ADMIN_ID]
        row = audit.rows[0]
        assert row["actor"] == "host" and row["action"] == AuditAction.UNLOCK and row["target"] == str(ADMIN_ID)
        assert row["result"] == "success" and row["details"] == {"via": "control_panel"}
        assert uow.scopes[0].is_platform

    @pytest.mark.parametrize("role", [RoleCode.PLATFORM_SUPPORT, RoleCode.TENANT_ADMIN, RoleCode.VIEWER])
    def test_other_roles_are_left_to_the_api(self, role):
        """
        @tc -
        @story US-SEC01-014
        """
        users = FakeUsers(_user(role=role))
        result, audit, _ = _run(users)
        assert result == "not_super_admin" and users.reset == [] and audit.rows == []

    def test_a_tenant_account_with_the_super_admin_code_is_not_unlocked(self):
        """
        @tc -
        @story US-SEC01-014
        """
        users = FakeUsers(_user(tenant=uuid.uuid4()))
        assert _run(users)[0] == "not_super_admin" and users.reset == []

    def test_an_unknown_name_changes_nothing(self):
        """
        @tc -
        @story US-SEC01-014
        """
        users = FakeUsers(None)
        result, audit, _ = _run(users, name="nobody")
        assert result == "not_found" and users.reset == [] and audit.rows == [] and users.asked == ["nobody"]

    def test_a_failed_unlock_is_not_audited_as_a_success(self):
        """
        @tc -
        @story US-SEC01-014
        """
        users, audit = FakeUsers(_user()), FakeAudit()
        with pytest.raises(RuntimeError):
            _run(users, audit=audit, uow=FakeUow(error=RuntimeError("db down")))
        assert audit.rows == []

    def test_an_audit_failure_reaches_the_host(self):
        """
        @tc -
        @story US-SEC01-014
        """
        with pytest.raises(RuntimeError):
            _run(FakeUsers(_user()), audit=FakeAudit(error=RuntimeError("audit store down")))
