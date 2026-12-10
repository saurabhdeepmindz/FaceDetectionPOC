"""
@file     apps/admin_api/composition/test_tenant_composition.py
@module   Admin API
@description
  Tests of TenantComposition and MailComposition.
  In plain words: the tenant routes exist on an app built from settings; a caller with no session is refused; with no mail settings the sender says no.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-08
"""
import asyncio
import logging

import httpx
from fastapi import FastAPI

from apps.admin_api.composition.mail_composition import MailComposition
from apps.admin_api.composition.tenant_composition import TenantComposition
from apps.admin_api.presenters.error_presenter import ErrorPresenter
from config.security_settings import SecuritySettings
from libs.common import UnauthorizedException


def settings(**kw):
    return SecuritySettings(environment="test", audit_hmac_key="a" * 40, secret_cipher_key="b" * 40, **kw)


async def no_session(request):
    raise UnauthorizedException("no session")


def call(method, url, **kw):
    app = FastAPI()
    ErrorPresenter.register(app)
    for router in TenantComposition(settings(), lambda: None, no_session).routers():
        app.include_router(router)

    async def run():
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://testserver") as c:
            return await c.request(method, url, **kw)
    return asyncio.run(run())


class TestTenantComposition:
    def test_create_route_exists_and_refuses_a_caller_with_no_session(self):
        """@tc TC-PLT01-002-E01"""
        assert call("POST", "/admin/v1/tenants", json={}, headers={"Idempotency-Key": "key-00000001"}).status_code == 401

    def test_resend_route_exists_and_refuses_a_caller_with_no_session(self):
        """@tc TC-PLT01-002-E01"""
        assert call("POST", "/admin/v1/tenants/00000000-0000-0000-0000-000000000001/invitation/resend").status_code == 401


class TestMailComposition:
    def test_not_set_up_means_no_and_one_plain_log_line(self, caplog):
        """@tc TC-PLT01-003-E01"""
        caplog.set_level(logging.WARNING)
        assert asyncio.run(MailComposition(settings()).invitation_sender("a@example.com", "tokenvalue")) is False
        assert "a@example.com" not in caplog.text and "tokenvalue" not in caplog.text

    def test_set_up_builds_the_mail_step(self):
        """@tc TC-PLT01-003-J01"""
        mail = MailComposition(settings(smtp_host="mail.example.org", smtp_from="no-reply@example.org", console_base_url="https://console.example.org"))
        assert mail.configured and mail.mail_service() is not None


class _Capture:
    def __init__(self, fail=False):
        self.sent, self.fail = [], fail

    async def __call__(self, headers, body):
        if self.fail:
            raise ConnectionError("down")
        self.sent.append((headers, body))


class _User:
    username = "asha@example.com"


class TestResetMail:
    def configured(self, sender):
        return MailComposition(settings(smtp_host="mail.example.org", smtp_from="no-reply@example.org", console_base_url="https://console.example.org/"), sender)

    def test_the_reset_link_goes_through_the_sender(self):
        """@tc TC-LGN01-006-J01"""
        sender = _Capture()
        asyncio.run(self.configured(sender).reset_deliver(_User(), "tok123"))
        headers, body = sender.sent[0]
        assert headers["To"] == "asha@example.com" and "https://console.example.org/set-password?token=tok123" in body

    def test_a_failing_sender_raises_nothing_and_logs_no_address_or_link(self, caplog):
        """@tc TC-LGN01-006-S01"""
        caplog.set_level(logging.WARNING)
        asyncio.run(self.configured(_Capture(fail=True)).reset_deliver(_User(), "tok123"))
        assert "asha@example.com" not in caplog.text and "tok123" not in caplog.text

    def test_without_mail_settings_nothing_is_sent(self):
        """@tc TC-LGN01-006-E01"""
        sender = _Capture()
        asyncio.run(MailComposition(settings(), sender).reset_deliver(_User(), "tok123"))
        assert sender.sent == []


class TestLockedNotice:
    def configured(self, sender):
        return MailComposition(settings(smtp_host="mail.example.org", smtp_from="no-reply@example.org", console_base_url="https://console.example.org/"), sender)

    def test_the_notice_links_to_the_page_with_the_kind_of_account_only(self):
        """@tc TC-LGN01-017-J05"""
        for code, kind in (("10001", "platform"), ("10002", "platform"), ("20001", "tenant_admin"), ("20002", "tenant_user")):
            sender = _Capture()
            user = type("U", (), {"username": "asha@example.com", "role_code": code})()
            asyncio.run(self.configured(sender).locked_notice_sender(user))
            headers, body = sender.sent[0]
            assert headers["To"] == "asha@example.com" and f"https://console.example.org/account-locked?who={kind}" in body and "token" not in body

    def test_a_failing_sender_or_no_settings_raises_nothing(self, caplog):
        """@tc TC-LGN01-017-S02"""
        caplog.set_level(logging.WARNING)
        user = type("U", (), {"username": "asha@example.com", "role_code": "20001"})()
        asyncio.run(self.configured(_Capture(fail=True)).locked_notice_sender(user))
        sender = _Capture()
        asyncio.run(MailComposition(settings(), sender).locked_notice_sender(user))
        assert sender.sent == [] and "asha@example.com" not in caplog.text
