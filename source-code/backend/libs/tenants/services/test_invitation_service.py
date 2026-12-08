"""
@file     libs/tenants/services/test_invitation_service.py
@module   Tenant administration
@description
  Tests of InvitationService.
  In plain words: send, resend, refusal after accept, mail failure.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-003
@subtask  ST-PLT01-003-BE-01
"""
import asyncio
import uuid

import pytest

from libs.common import TenantScope
from libs.database.services.unit_of_work_fakes import FakeSessionFactory
from libs.database.services.unit_of_work_service import UnitOfWorkService
from libs.tenants import (
    FirstAdminPort,
    FirstAdminRef,
    InvitationAlreadyAcceptedException,
    TenantNotFoundException,
)
from libs.tenants.services.invitation_service import InvitationService

TENANT, USER = uuid.uuid4(), uuid.uuid4()
SCOPE = TenantScope.platform_wide("actor-1")


class Port(FirstAdminPort):
    def __init__(self, state="pending", has_admin=True):
        self.state, self.has_admin, self.issued = state, has_admin, 0

    async def create_first_admin(self, tenant_id, name, email): ...
    async def cancel_open_invitations(self, user_id): ...

    async def issue_invitation(self, user_id):
        self.issued += 1
        return f"raw-{self.issued}"

    async def find_first_admin(self, tenant_id):
        return FirstAdminRef(USER, "asha@example.com") if self.has_admin else None

    async def invitation_state(self, tenant_id, user_id):
        return self.state


class Mail:
    def __init__(self, result=True, error=None):
        self.result, self.error, self.sent = result, error, []

    async def __call__(self, email, raw):
        if self.error:
            raise self.error
        self.sent.append((email, raw))
        return self.result


def build(port, mail):
    return InvitationService(UnitOfWorkService(FakeSessionFactory()), lambda _session: port, mail)


class TestInvitationService:
    def test_send_issues_one_link_and_mails_the_given_address(self):
        """@tc TC-PLT01-003-J01"""
        port, mail = Port(), Mail()
        assert asyncio.run(build(port, mail).send_first_admin_invitation(SCOPE, USER, "asha@example.com")) is True
        assert mail.sent == [("asha@example.com", "raw-1")]

    def test_a_failed_mail_gives_false_and_keeps_the_link(self):
        """@tc TC-PLT01-003-S02"""
        port = Port()
        assert asyncio.run(build(port, Mail(result=False)).send_first_admin_invitation(SCOPE, USER, "a@example.com")) is False and port.issued == 1

    def test_a_mail_that_raises_gives_false_with_no_detail(self):
        """@tc TC-PLT01-003-S02"""
        assert asyncio.run(build(Port(), Mail(error=RuntimeError("smtp password=hunter2"))).send_first_admin_invitation(SCOPE, USER, "a@example.com")) is False

    def test_resend_mails_the_address_of_the_account(self):
        """@tc TC-PLT01-003-P01"""
        port, mail = Port(), Mail()
        assert asyncio.run(build(port, mail).resend(SCOPE, TENANT)) is True
        assert mail.sent == [("asha@example.com", "raw-1")]

    def test_resend_after_the_password_was_set_is_refused_and_nothing_is_made(self):
        """@tc TC-PLT01-003-P01"""
        port, mail = Port(state="accepted"), Mail()
        with pytest.raises(InvitationAlreadyAcceptedException):
            asyncio.run(build(port, mail).resend(SCOPE, TENANT))
        assert port.issued == 0 and mail.sent == []

    def test_resend_for_a_tenant_without_a_first_administrator_is_not_found(self):
        """@tc TC-PLT01-003-J01"""
        with pytest.raises(TenantNotFoundException):
            asyncio.run(build(Port(has_admin=False), Mail()).resend(SCOPE, TENANT))
