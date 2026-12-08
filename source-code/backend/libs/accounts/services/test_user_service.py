"""
@file     libs/accounts/services/test_user_service.py
@module   Access control
@description
  UserService: role change and unlock, checked against the role matrix and written to the audit log.
  In plain words: only an allowed actor can change a role; the change is saved in one step and audited.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/services/test_user_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-004, US-SEC01-014
@subtask  ST-SEC01-004-BE-01
"""

import asyncio
import uuid
from types import SimpleNamespace

import pytest

from libs.access import RolePermissionPolicy
from libs.accounts.services.user_service import UserService
from libs.audit import AuditAction, InMemoryAuditWriter
from libs.common import KIND_USER, BaseApiException, ForbiddenException, Principal, RoleCode

TENANT = "11111111-1111-4111-8111-111111111111"
USER_ID = uuid.UUID("00000000-0000-4000-8000-000000000001")
ADMIN_ID = uuid.UUID("00000000-0000-4000-8000-000000000002")


class Users:
    def __init__(self, role=RoleCode.VIEWER, tenant=TENANT):
        self.role, self.tenant, self.unlocked = role, tenant, []

    async def get(self, user_id):
        return None if user_id != USER_ID else SimpleNamespace(id=user_id, role_code=str(int(self.role)), tenant_id=self.tenant)

    async def set_role(self, user_id, role_code):
        self.role = RoleCode(int(role_code))

    async def reset_failures(self, user_id):
        self.unlocked.append(user_id)


class Uow:
    """Runs the steps in order like the real unit of work; `fail` makes every run fail before any step."""

    def __init__(self, fail=False):
        self.fail, self.scopes = fail, []

    async def run(self, scope, steps):
        self.scopes.append(scope)
        if self.fail:
            raise BaseApiException()
        return [await step() for step in steps]


def _build(role=RoleCode.VIEWER, tenant=TENANT, uow=None):
    users, audit = Users(role, tenant), InMemoryAuditWriter()
    return UserService(users, audit, RolePermissionPolicy(), uow or Uow()), users, audit


def _actor(role=RoleCode.TENANT_ADMIN, tenant=TENANT):
    return Principal(KIND_USER, str(ADMIN_ID), tenant, role)


def _run(coro):
    return asyncio.run(coro)


class TestUserService:
    """
    @class TestUserService
    @story US-SEC01-004, US-SEC01-014
    @subtask ST-SEC01-004-BE-01
    In plain words: a role change is allowed, saved, audited and applies on the next request.
    """

    @pytest.mark.security
    def test_tc_sec01_004_s01(self):
        """
        @tc TC-SEC01-004-S01
        @story US-SEC01-004, US-SEC01-014
        @ac AC-SEC01-004-01
        In plain words: a Tenant Administrator makes a user Tenant Administrator; the role is saved and one audit
        entry holds who, whom, old role and new role; the tenant scope is the actor's tenant.
        """
        service, users, audit = _build()
        uow = service._uow
        _run(service.change_role(_actor(), USER_ID, RoleCode.TENANT_ADMIN))
        assert users.role == RoleCode.TENANT_ADMIN
        entry = audit.entries[0]
        assert entry["action"] == AuditAction.ROLE_CHANGE and entry["result"] == "success"
        assert entry["actor"] == str(ADMIN_ID) and entry["target"] == str(USER_ID)
        assert entry["details"] == {"old_role": "VIEWER", "new_role": "TENANT_ADMIN"}
        assert uow.scopes[0].tenant_id == TENANT

    @pytest.mark.security
    @pytest.mark.parametrize("actor_role", [RoleCode.VIEWER, RoleCode.PLATFORM_SUPPORT])
    def test_actor_without_the_right_is_refused_and_nothing_changes(self, actor_role):
        """
        @tc TC-SEC01-004-S01
        @story US-SEC01-004, US-SEC01-014
        @ac AC-SEC01-004-01
        In plain words: a Viewer or a Platform Support user cannot change roles; no change, no audit entry.
        """
        service, users, audit = _build()
        with pytest.raises(ForbiddenException):
            _run(service.change_role(_actor(actor_role), USER_ID, RoleCode.TENANT_ADMIN))
        assert users.role == RoleCode.VIEWER and audit.entries == []

    @pytest.mark.security
    def test_tenant_admin_cannot_set_a_platform_role(self):
        """
        @tc TC-SEC01-004-S01
        @story US-SEC01-004, US-SEC01-014
        @ac AC-SEC01-004-01
        In plain words: a Tenant Administrator granting a platform role is refused and nothing changes.
        """
        service, users, audit = _build()
        with pytest.raises(ForbiddenException):
            _run(service.change_role(_actor(), USER_ID, RoleCode.PLATFORM_SUPER_ADMIN))
        assert users.role == RoleCode.VIEWER and audit.entries == []

    @pytest.mark.security
    def test_tenant_admin_cannot_change_a_user_of_another_tenant(self):
        """
        @tc TC-SEC01-004-S01
        @story US-SEC01-004, US-SEC01-014
        @ac AC-SEC01-004-01
        In plain words: a user of another tenant is refused with the same error as one the actor may not touch.
        """
        service, users, audit = _build(tenant="22222222-2222-4222-8222-222222222222")
        with pytest.raises(ForbiddenException):
            _run(service.change_role(_actor(), USER_ID, RoleCode.TENANT_ADMIN))
        assert users.role == RoleCode.VIEWER and audit.entries == []

    @pytest.mark.parametrize("bad", [None, 12345, "20001x", True])
    def test_target_that_is_not_a_role_code_is_refused(self, bad):
        """
        @tc TC-SEC01-004-S01
        @story US-SEC01-004, US-SEC01-014
        @ac AC-SEC01-004-01
        In plain words: a value that is not one of the four role codes changes nothing.
        """
        service, users, audit = _build()
        with pytest.raises(ForbiddenException):
            _run(service.change_role(_actor(), USER_ID, bad))
        assert users.role == RoleCode.VIEWER and audit.entries == []

    @pytest.mark.security
    def test_tenant_admin_without_a_tenant_cannot_touch_a_platform_user(self):
        """
        @tc TC-SEC01-004-S01
        @story US-SEC01-004, US-SEC01-014
        @ac AC-SEC01-004-01
        In plain words: two empty tenant ids never count as the same tenant.
        """
        service, users, audit = _build(tenant=None)
        with pytest.raises(ForbiddenException):
            _run(service.change_role(_actor(tenant=None), USER_ID, RoleCode.TENANT_ADMIN))
        assert users.role == RoleCode.VIEWER and audit.entries == []

    def test_unknown_user_is_refused_like_a_forbidden_one(self):
        """
        @tc -
        @story US-SEC01-004, US-SEC01-014
        @ac AC-SEC01-004-01
        In plain words: an id with no account gives the same 403, so the answer does not tell what exists.
        """
        service, _, audit = _build()
        with pytest.raises(ForbiddenException):
            _run(service.change_role(_actor(), uuid.uuid4(), RoleCode.TENANT_ADMIN))
        assert audit.entries == []

    def test_a_failed_save_writes_no_success_entry(self):
        """
        @tc -
        @story US-SEC01-004, US-SEC01-014
        @ac AC-SEC01-004-01
        In plain words: when the unit of work fails, the role stays and no audit entry says it worked.
        """
        service, users, audit = _build(uow=Uow(fail=True))
        with pytest.raises(BaseApiException):
            _run(service.change_role(_actor(), USER_ID, RoleCode.TENANT_ADMIN))
        assert users.role == RoleCode.VIEWER and audit.entries == []

    def test_unlock_resets_the_failures_and_is_audited(self):
        """
        @tc -
        @story US-SEC01-004, US-SEC01-014
        @ac AC-SEC01-004-01
        In plain words: a Tenant Administrator unlocks a user of the own tenant; an unlock entry is written.
        """
        service, users, audit = _build()
        _run(service.unlock_account(_actor(), USER_ID))
        assert users.unlocked == [USER_ID] and audit.entries[0]["action"] == AuditAction.UNLOCK

    def test_unlock_by_a_viewer_is_refused(self):
        """
        @tc -
        @story US-SEC01-004, US-SEC01-014
        @ac AC-SEC01-004-01
        In plain words: a Viewer cannot unlock an account.
        """
        service, users, _ = _build()
        with pytest.raises(ForbiddenException):
            _run(service.unlock_account(_actor(RoleCode.VIEWER), USER_ID))
        assert users.unlocked == []
