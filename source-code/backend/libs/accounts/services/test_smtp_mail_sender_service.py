"""
@file     libs/accounts/services/test_smtp_mail_sender_service.py
@module   Session and credentials
@description
  Tests of SmtpMailSender.
  In plain words: a message reaches a fake mail server with its headers and body; a refused connection raises a plain error with no address or link.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-003
@subtask  ST-PLT01-003-BE-06
"""
import asyncio
import socket
import threading

import pytest
from pydantic import SecretStr

from config.security_settings import SecuritySettings
from libs.accounts.services.smtp_mail_sender_service import MailNotSentError, SmtpMailSender


class FakeMailServer:
    """A tiny SMTP server on a free local port that keeps what it was sent."""

    def __init__(self, refuse_data=False):
        self.refuse_data, self.lines, self.commands = refuse_data, [], []
        self._sock = socket.socket()
        self._sock.bind(("127.0.0.1", 0))
        self._sock.listen(1)
        self.port = self._sock.getsockname()[1]
        threading.Thread(target=self._serve, daemon=True).start()

    def _serve(self):
        conn, _ = self._sock.accept()
        with conn, conn.makefile("rwb") as f:
            f.write(b"220 fake ready\r\n"); f.flush()
            in_data = False
            for raw in f:
                line = raw.decode().rstrip("\r\n")
                if in_data:
                    if line == ".":
                        in_data = False
                        f.write(b"250 queued\r\n"); f.flush()
                    else:
                        self.lines.append(line)
                    continue
                self.commands.append(line.split(" ")[0].upper())
                verb = line.upper()
                if verb.startswith("DATA"):
                    in_data = True
                    f.write((b"554 no\r\n" if self.refuse_data else b"354 go\r\n")); f.flush()
                    in_data = not self.refuse_data
                elif verb.startswith("QUIT"):
                    f.write(b"221 bye\r\n"); f.flush(); return
                else:
                    f.write(b"250 ok\r\n"); f.flush()


def settings(port, **kw):
    base = dict(environment="test", smtp_host="127.0.0.1", smtp_port=port, smtp_from="no-reply@example.org", smtp_starttls=False, outside_call_timeout_seconds=2)
    return SecuritySettings(**{**base, **kw})


class TestSmtpMailSender:
    def test_a_message_reaches_the_server_with_headers_and_body(self):
        """@tc TC-PLT01-003-J01"""
        server = FakeMailServer()
        asyncio.run(SmtpMailSender(settings(server.port))({"To": "a@example.com", "Subject": "Hello"}, "Open: https://c.example.org/set-password?token=abc"))
        text = "\n".join(server.lines)
        assert "To: a@example.com" in text and "Subject: Hello" in text and "From: no-reply@example.org" in text and "token=abc" in text

    def test_a_server_that_is_not_there_gives_a_plain_error(self):
        """@tc TC-PLT01-003-E01"""
        port = FakeMailServer().port
        dead = socket.socket(); dead.bind(("127.0.0.1", 0)); free = dead.getsockname()[1]; dead.close()
        with pytest.raises(MailNotSentError) as seen:
            asyncio.run(SmtpMailSender(settings(free))({"To": "a@example.com", "Subject": "S"}, "link token=secretvalue"))
        assert "a@example.com" not in str(seen.value) and "secretvalue" not in str(seen.value) and port != free

    def test_a_refused_message_gives_a_plain_error(self):
        """@tc TC-PLT01-003-E01"""
        server = FakeMailServer(refuse_data=True)
        with pytest.raises(MailNotSentError):
            asyncio.run(SmtpMailSender(settings(server.port))({"To": "a@example.com", "Subject": "S"}, "body"))

    def test_host_and_sender_are_needed(self):
        """@tc TC-PLT01-003-E01"""
        with pytest.raises(ValueError):
            SmtpMailSender(SecuritySettings(environment="test"))

    def test_the_password_is_a_secret_and_encryption_is_on_by_default(self):
        """@tc TC-PLT01-003-S01"""
        s = SecuritySettings(environment="test", smtp_password=SecretStr("x" * 12))
        assert s.smtp_starttls is True and "x" * 12 not in repr(s)
