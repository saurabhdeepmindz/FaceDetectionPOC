"""
@file     libs/accounts/services/test_sendgrid_mail_sender_service.py
@module   Session and credentials
@description
  Tests of the SendGrid sender against a small local web server.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none (R79)
@lld-synced v0.1
@status   built
@story    US-PLT01-003
@subtask  ST-PLT01-003-BE-06
"""
import asyncio
import json
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest
from pydantic import SecretStr

from config.security_settings import SecuritySettings
from libs.accounts import MailNotSentError, SendGridMailSender, SmtpMailSender, make_mail_sender

KEY = "SG.test-key-not-real"


def server(status: int):
    seen: dict = {}

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):  # noqa: N802
            seen["auth"], seen["body"] = self.headers.get("Authorization"), json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            self.send_response(status)
            self.end_headers()

        def log_message(self, *args):
            pass

    httpd = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, seen


def settings(**more):
    return SecuritySettings(environment="test", smtp_from="no-reply@example.org", sendgrid_api_key=SecretStr(KEY), outside_call_timeout_seconds=3, **more)


class TestSendGridMailSender:
    def test_posts_to_and_subject_with_the_key_and_the_sender_address(self):
        """@tc TC-PLT01-003-P20"""
        httpd, seen = server(202)
        try:
            asyncio.run(SendGridMailSender(settings(), f"http://127.0.0.1:{httpd.server_port}/v3/mail/send")({"To": "a@b.org", "Subject": "Hello"}, "body text"))
        finally:
            httpd.shutdown()
        assert seen["auth"] == "Bearer " + KEY
        assert seen["body"]["personalizations"] == [{"to": [{"email": "a@b.org"}]}] and seen["body"]["from"] == {"email": "no-reply@example.org"}
        assert seen["body"]["subject"] == "Hello" and seen["body"]["content"][0]["value"] == "body text"

    def test_a_refusal_is_a_plain_error_without_key_or_address(self):
        """@tc TC-PLT01-003-S20"""
        httpd, _ = server(401)
        try:
            with pytest.raises(MailNotSentError) as caught:
                asyncio.run(SendGridMailSender(settings(), f"http://127.0.0.1:{httpd.server_port}/")({"To": "a@b.org", "Subject": "x"}, "b"))
        finally:
            httpd.shutdown()
        assert KEY not in str(caught.value) and "a@b.org" not in str(caught.value)

    def test_the_key_chooses_the_sender(self):
        """@tc TC-PLT01-003-P21"""
        assert isinstance(make_mail_sender(settings()), SendGridMailSender)
        assert isinstance(make_mail_sender(SecuritySettings(environment="test", smtp_host="127.0.0.1", smtp_from="a@b.org")), SmtpMailSender)

    def test_a_blank_key_means_smtp(self):
        """@tc TC-PLT01-003-P22"""
        blank = SecuritySettings(environment="test", smtp_host="127.0.0.1", smtp_from="a@b.org", sendgrid_api_key="")
        assert blank.sendgrid_api_key is None and isinstance(make_mail_sender(blank), SmtpMailSender)


class TestResendMailSender:
    def test_posts_the_message_with_the_key_and_a_refusal_is_a_plain_error(self):
        """@tc TC-PLT01-003-P23"""
        from libs.accounts import ResendMailSender

        httpd, seen = server(200)
        try:
            cfg = SecuritySettings(environment="test", smtp_from="no-reply@example.org", resend_api_key=SecretStr(KEY), outside_call_timeout_seconds=3)
            asyncio.run(ResendMailSender(cfg, f"http://127.0.0.1:{httpd.server_port}/emails")({"To": "a@b.org", "Subject": "Hi"}, "text"))
        finally:
            httpd.shutdown()
        assert seen["auth"] == "Bearer " + KEY and seen["body"] == {"from": "no-reply@example.org", "to": ["a@b.org"], "subject": "Hi", "text": "text"}
        httpd, _ = server(403)
        try:
            with pytest.raises(MailNotSentError) as caught:
                asyncio.run(ResendMailSender(cfg, f"http://127.0.0.1:{httpd.server_port}/emails")({"To": "a@b.org", "Subject": "Hi"}, "text"))
        finally:
            httpd.shutdown()
        assert KEY not in str(caught.value) and make_mail_sender(cfg).__class__.__name__ == "ResendMailSender"
