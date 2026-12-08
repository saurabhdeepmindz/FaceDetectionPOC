"""
@file     apps/admin_api/utils/test_platform_admin_seed_util.py
@module   Admin API
@description
  Tests of PlatformAdminSeed.
  In plain words: the seeded account is invited, has no tenant and no usable password, and the link is kept only as a hash; a second seed of the same address is refused.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-019
@subtask  ST-LGN01-019-BE-10
"""
import asyncio

import pytest

from apps.admin_api.utils.platform_admin_seed_util import PlatformAdminSeed
from apps.admin_api.utils.test_first_admin_adapter_util import MemoryLinks, MemoryUsers
from libs.accounts import InvitationLinkService, PasswordHashService
from libs.common import ConflictException, FakeClock, InvalidRequestException, SecureTokenService


def seeder():
    users, links, tokens = MemoryUsers(), MemoryLinks(), SecureTokenService()
    return PlatformAdminSeed(users, InvitationLinkService(links, tokens, FakeClock()), PasswordHashService(), tokens), users, links


class TestPlatformAdminSeed:
    def test_makes_an_invited_super_administrator_with_no_tenant(self):
        """@tc TC-LGN01-019-J01"""
        s, users, _ = seeder()
        asyncio.run(s.seed(" Root@Example.com "))
        u = next(iter(users.rows.values()))
        assert (u.username, u.tenant_id, u.status, u.role_code) == ("root@example.com", None, "invited", "10001") and u.password_hash.startswith("$argon2")

    def test_the_link_value_is_returned_once_and_stored_only_as_a_hash(self):
        """@tc TC-LGN01-019-S01"""
        s, _, links = seeder()
        raw = asyncio.run(s.seed("root@example.com"))
        assert raw and all(raw not in str(vars(row)) for row in links.rows.values()) and len(links.rows) == 1

    def test_the_same_address_twice_is_a_conflict(self):
        """@tc TC-LGN01-019-E01"""
        s, _, _ = seeder()
        asyncio.run(s.seed("root@example.com"))
        with pytest.raises(ConflictException):
            asyncio.run(s.seed("ROOT@example.com"))

    @pytest.mark.parametrize("bad", ["", "no-at-sign", "a b@example.com", "x" * 260 + "@example.com", None])
    def test_a_bad_address_is_refused(self, bad):
        """@tc TC-LGN01-019-E01"""
        s, users, _ = seeder()
        with pytest.raises(InvalidRequestException):
            asyncio.run(s.seed(bad))
        assert not users.rows
