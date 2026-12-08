"""
@file     tests/security/test_create_super_admin_command.py
@module   Access control
@description
  Security cases of the first Super Administrator command.
  In plain words: no password set or shown, one link, no second account for the same address, audited.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-014
@subtask  ST-LGN01-014-BE-04
@contract -
"""
import asyncio
import inspect

import pytest

from apps.control_panel.commands import create_super_admin_command as module
from apps.control_panel.commands.create_super_admin_command import CreateSuperAdminCommand
from libs.accounts import InvitationLinkService, PasswordHashService
from libs.audit import AuditAction, InMemoryAuditWriter
from libs.common import FakeClock, SecureTokenService
from tests.security.helpers.memory_account_stores import MemoryLinks
from tests.security.helpers.memory_admin_user_repository import MemoryAdminUserRepository

pytestmark = pytest.mark.security


class Kit:
    def __init__(self):
        self.users, self.audit, self.sent = MemoryAdminUserRepository(), InMemoryAuditWriter(), []
        self.hasher = PasswordHashService()
        links = InvitationLinkService(MemoryLinks(), SecureTokenService(), FakeClock())

        async def send(address, token):
            self.sent.append((address, token))
        self.cmd = CreateSuperAdminCommand(self.users, self.hasher, links, self.audit, send)

    def run(self, email="Owner@Example.org"):
        return asyncio.run(self.cmd.run(email))


class TestCreateSuperAdminCommand:
    def test_creates_without_password(self):
        """@tc TC-LGN01-014-S01"""
        k = Kit()
        assert k.run() == "created"
        user = next(iter(k.users.users.values()))
        assert (user.username, user.role_code, user.status, user.tenant_id) == ("owner@example.org", "10001", "invited", None)
        for guess in ("admin", "password", "changeme", "Admin@123", "owner@example.org"):
            assert k.hasher.verify(guess, user.password_hash) is False

    def test_two_accounts_get_different_hashes(self):
        """@tc TC-LGN01-014-S01"""
        k = Kit()
        k.run("a@example.org"); k.run("b@example.org")
        a, b = k.users.users.values()
        assert a.password_hash != b.password_hash

    def test_invitation_sent_once_and_only_to_the_sender(self):
        """@tc TC-LGN01-014-P01"""
        k = Kit()
        k.run()
        assert len(k.sent) == 1 and k.sent[0][0] == "owner@example.org" and len(k.sent[0][1]) >= 43
        assert k.sent[0][1] not in str(k.audit.entries)

    def test_second_run_refused(self):
        """@tc TC-LGN01-014-P02"""
        k = Kit()
        k.run()
        assert k.run("owner@example.org") == "exists" and len(k.users.users) == 1 and len(k.sent) == 1

    def test_audit_entry(self):
        """@tc TC-LGN01-014-P01"""
        k = Kit()
        k.run()
        e = k.audit.entries[0]
        assert e["actor"] == "host" and e["action"] == AuditAction.ADMIN_ACTION and e["details"]["event"] == "super_admin_created"

    def test_no_default_credential_in_production_profile(self):
        """@tc TC-LGN01-014-S01"""
        text = inspect.getsource(module).lower()
        assert "password=" not in text.replace("password_hash=", "") and "default" not in text.replace("no default", "")

    @pytest.mark.parametrize("bad", ["", "no-at-sign", "a@b", "a b@example.org", "a@example.org\nBcc: x@y.org", "x" * 300 + "@example.org", None, 5])
    def test_bad_address_is_refused(self, bad):
        """@tc TC-LGN01-014-P02"""
        with pytest.raises(ValueError):
            CreateSuperAdminCommand.validate_email(bad)

    def test_arguments_read_only_the_email(self):
        """@tc TC-LGN01-014-S01"""
        assert CreateSuperAdminCommand.parse_args(["--email", "A@Example.org"]) == "a@example.org"
        for bad in (["--email", "a@example.org", "--password", "x"], [], ["--password", "x"]):
            with pytest.raises((ValueError, SystemExit)):
                CreateSuperAdminCommand.parse_args(bad)
