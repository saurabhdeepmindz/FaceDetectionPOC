"""
@file     apps/admin_api/utils/test_first_admin_adapter_util.py
@module   Tenant administration
@description
  Tests of FirstAdminAdapter.
  In plain words: invited account, no usable password, the link is hashed, state reading.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-07
"""
import asyncio
import uuid

import pytest

from apps.admin_api.utils.first_admin_adapter_util import FirstAdminAdapter
from libs.accounts import AdminUserRepository, InvitationLinkService, PasswordHashService
from libs.accounts.repositories.invitation_link.contract import InvitationLinkRepository
from libs.common import ConflictException, FakeClock, SecureTokenService

TENANT, OTHER = uuid.uuid4(), uuid.uuid4()


class MemoryUsers(AdminUserRepository):
    def __init__(self):
        self.rows = {}

    async def create(self, user):
        if any(u.username == user.username for u in self.rows.values()):
            raise ConflictException("user name already exists")
        self.rows[user.id] = user
        return user

    async def get_by_id(self, user_id):
        return self.rows.get(user_id)

    async def get_first_for_tenant(self, tenant_id, role_code):
        return next((u for u in self.rows.values() if u.tenant_id == tenant_id and u.role_code == role_code), None)

    async def get_by_username(self, username): ...
    async def bump_failed_attempts(self, user_id): ...
    async def set_locked(self, user_id, now): ...
    async def clear_attempts(self, user_id): ...


class MemoryLinks(InvitationLinkRepository):
    def __init__(self):
        self.rows = {}

    async def add(self, link):
        self.rows[link.id] = link
        return link

    async def get_by_hash(self, token_hash):
        return next((r for r in self.rows.values() if r.token_hash == token_hash), None)

    async def cancel_open(self, user_id, now):
        n = 0
        for r in self.rows.values():
            if r.user_id == user_id and r.used_at is None and r.cancelled_at is None:
                r.cancelled_at, n = now, n + 1
        return n

    async def mark_used(self, link_id, now): ...


def adapter():
    users, links = MemoryUsers(), MemoryLinks()
    tokens = SecureTokenService()
    return FirstAdminAdapter(users, InvitationLinkService(links, tokens, FakeClock()), PasswordHashService(), tokens), users, links


class TestFirstAdminAdapter:
    def test_creates_an_invited_tenant_administrator_with_no_usable_password(self):
        """@tc TC-PLT01-002-P01"""
        a, users, _ = adapter()
        uid = asyncio.run(a.create_first_admin(TENANT, "Asha Rao", " Asha@Example.com "))
        u = users.rows[uid]
        assert (u.username, u.tenant_id, u.status, u.role_code) == ("asha@example.com", TENANT, "invited", "20001")
        assert u.password_hash.startswith("$argon2")

    def test_an_address_in_use_is_a_conflict(self):
        """@tc TC-PLT01-002-P03"""
        a, _, _ = adapter()
        asyncio.run(a.create_first_admin(TENANT, "A", "a@example.com"))
        with pytest.raises(ConflictException):
            asyncio.run(a.create_first_admin(OTHER, "B", "A@example.com"))

    def test_the_invitation_is_kept_only_as_a_hash(self):
        """@tc TC-PLT01-002-P01"""
        a, _, links = adapter()
        uid = asyncio.run(a.create_first_admin(TENANT, "A", "a@example.com"))
        raw = asyncio.run(a.issue_invitation(uid))
        assert len(raw) >= 43 and all(raw not in str(v.__dict__) for v in links.rows.values())
        assert next(iter(links.rows.values())).token_hash != raw

    def test_a_new_invitation_cancels_the_older_one_and_cancel_closes_all(self):
        """@tc TC-PLT01-003-P01"""
        a, _, links = adapter()
        uid = asyncio.run(a.create_first_admin(TENANT, "A", "a@example.com"))
        asyncio.run(a.issue_invitation(uid))
        asyncio.run(a.issue_invitation(uid))
        assert sum(r.cancelled_at is None for r in links.rows.values()) == 1
        assert asyncio.run(a.cancel_open_invitations(uid)) == 1

    def test_finds_the_first_administrator_of_a_tenant(self):
        """@tc TC-PLT01-003-J01"""
        a, _, _ = adapter()
        uid = asyncio.run(a.create_first_admin(TENANT, "A", "a@example.com"))
        ref = asyncio.run(a.find_first_admin(TENANT))
        assert (ref.user_id, ref.email) == (uid, "a@example.com") and asyncio.run(a.find_first_admin(OTHER)) is None

    def test_state_pending_accepted_or_none(self):
        """@tc TC-PLT01-003-P02"""
        a, users, _ = adapter()
        uid = asyncio.run(a.create_first_admin(TENANT, "A", "a@example.com"))
        assert asyncio.run(a.invitation_state(TENANT, uid)) == "pending"
        users.rows[uid].status = "active"
        assert asyncio.run(a.invitation_state(TENANT, uid)) == "accepted"
        assert asyncio.run(a.invitation_state(OTHER, uid)) is None
        assert asyncio.run(a.invitation_state(TENANT, uuid.uuid4())) is None
