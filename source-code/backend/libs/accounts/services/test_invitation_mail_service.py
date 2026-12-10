"""
@file     libs/accounts/services/test_invitation_mail_service.py
@module   Session and credentials
@description
  Tests of InvitationMailService.
  In plain words: one send, retries, time limit, header safety, no leak of the link.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-003
@subtask  ST-PLT01-003-BE-05
"""
import asyncio
import logging

import pytest

from libs.accounts.services.invitation_mail_service import InvitationMailService
from libs.common import MailHeaderService

TOKEN = "T" * 43


class Sender:
    def __init__(self, fail_first=0, slow=False):
        self.calls, self.fail_first, self.slow, self.sent = 0, fail_first, slow, []

    async def __call__(self, headers, body):
        self.calls += 1
        if self.slow:
            await asyncio.sleep(1)
        if self.calls <= self.fail_first:
            raise ConnectionError("smtp password=hunter2 host=10.0.0.5")
        self.sent.append((headers, body))


def service(sender, waits=None, **kw):
    async def fake_sleep(s):
        (waits if waits is not None else []).append(s)
    return InvitationMailService(sender, MailHeaderService(), "https://console.example.org/", sleep=fake_sleep, timeout_seconds=0.05, **kw)


class TestInvitationMailService:
    def test_sends_one_message_to_the_address_with_the_link(self):
        """@tc TC-PLT01-003-J01"""
        s = Sender()
        assert asyncio.run(service(s).send_link("a@example.com", TOKEN)) is True
        headers, body = s.sent[0]
        assert headers["To"] == "a@example.com" and f"https://console.example.org/set-password?token={TOKEN}" in body

    def test_retries_with_growing_waits_then_succeeds(self):
        """@tc TC-PLT01-003-S02"""
        s, waits = Sender(fail_first=2), []
        assert asyncio.run(service(s, waits).send_link("a@example.com", TOKEN)) is True
        assert s.calls == 3 and waits == [0.5, 1.0]

    def test_gives_up_after_the_tries_with_no_detail(self, caplog):
        """@tc TC-PLT01-003-S02"""
        s = Sender(fail_first=9)
        with caplog.at_level(logging.WARNING):
            assert asyncio.run(service(s).send_link("a@example.com", TOKEN)) is False
        assert s.calls == 3
        assert TOKEN not in caplog.text and "hunter2" not in caplog.text and "10.0.0.5" not in caplog.text
        assert "3 tries" in caplog.text and "ConnectionError" in caplog.text and "a@example.com" not in caplog.text

    def test_a_sent_mail_leaves_one_line_with_no_address_or_link(self, caplog):
        """@tc TC-PLT01-003-J02"""
        with caplog.at_level(logging.INFO):
            assert asyncio.run(service(Sender()).send_link("a@example.com", TOKEN)) is True
        assert "invitation mail sent (try 1 of 3)" in caplog.text and "a@example.com" not in caplog.text and TOKEN not in caplog.text

    def test_a_slow_sender_is_cut_off(self):
        """@tc TC-PLT01-003-S02"""
        s = Sender(slow=True)
        assert asyncio.run(service(s, extra_tries=0).send_link("a@example.com", TOKEN)) is False and s.calls == 1

    def test_an_address_with_a_line_break_or_two_addresses_is_not_sent(self):
        """@tc TC-PLT01-003-S02"""
        s = Sender()
        for bad in ("a@example.com\r\nBcc: x@example.org", "a@example.com,b@example.com", ""):
            assert asyncio.run(service(s).send_link(bad, TOKEN)) is False
        assert s.calls == 0

    def test_settings_are_checked(self):
        """@tc TC-PLT01-003-P01"""
        for bad in ({"link_base": ""}, {"timeout_seconds": 0}, {"extra_tries": 4}):
            args = {"link_base": "https://x.example.org", "timeout_seconds": 1.0, "extra_tries": 1, **bad}
            with pytest.raises(ValueError):
                InvitationMailService(Sender(), MailHeaderService(), **args)
