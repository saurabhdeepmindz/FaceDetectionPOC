"""
@file     libs/accounts/services/sendgrid_mail_sender_service.py
@module   Session and credentials
@description
  SendGridMailSender: sends one prepared message through the SendGrid web service over HTTPS (port 443).
  In plain words: the same job as the SMTP sender for hosts that block outgoing mail ports (Railway Hobby plan); a failure carries no address, link or key.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none (R79)
@lld-synced v0.1
@status   built
@story    US-PLT01-003
@subtask  ST-PLT01-003-BE-06
@contract C-PLT01-06
@owasp   A02 A05 AC-SEC-PLT-05-08
"""
import asyncio
import json
import urllib.error
import urllib.request

from config.security_settings import SecuritySettings
from libs.accounts.services.smtp_mail_sender_service import MailNotSentError

ENDPOINT = "https://api.sendgrid.com/v3/mail/send"


class SendGridMailSender:
    """
    @class SendGridMailSender
    @story US-PLT01-003
    @subtask ST-PLT01-003-BE-06
    @contract C-PLT01-06
    @owasp A02 A05 AC-SEC-PLT-05-08
    In plain words: `await sender(headers, body)` posts the message (To and Subject from the headers, From from the setting) to SendGrid with the API key in the
    Authorization header. The sender address must be a verified sender in SendGrid. The key is read from the setting when needed and never put in an error.
    @dependencies SecuritySettings
    Class RTM: US-PLT01-003 | ST-PLT01-003-BE-06 | C-PLT01-06 | A02 A05 AC-SEC-PLT-05-08
    """

    def __init__(self, settings: SecuritySettings, endpoint: str = ENDPOINT) -> None:
        if settings.sendgrid_api_key is None or not settings.smtp_from:
            raise ValueError("the SendGrid key and the sender address are needed")
        self._s, self._endpoint = settings, endpoint

    async def __call__(self, headers: dict[str, str], body: str) -> None:
        payload = {"personalizations": [{"to": [{"email": headers["To"]}]}], "from": {"email": self._s.smtp_from},
                   "subject": headers.get("Subject", ""), "content": [{"type": "text/plain", "value": body}]}
        try:
            await asyncio.to_thread(self._post, payload)
        except (OSError, urllib.error.URLError, KeyError) as error:
            raise MailNotSentError("the mail service did not take the message") from error

    def _post(self, payload: dict) -> None:
        request = urllib.request.Request(self._endpoint, data=json.dumps(payload).encode("utf-8"), method="POST",  # noqa: S310 (fixed https address)
                                         headers={"Authorization": "Bearer " + self._s.sendgrid_api_key.get_secret_value(), "Content-Type": "application/json"})
        with urllib.request.urlopen(request, timeout=self._s.outside_call_timeout_seconds) as reply:  # noqa: S310  # nosec B310 (the address is a fixed https constant; only tests pass another)
            if reply.status not in (200, 202):
                raise OSError("not accepted")


def make_mail_sender(settings: SecuritySettings):
    """A web-service sender when its key is set (they work where outgoing mail ports are blocked): Resend first, then SendGrid; otherwise the SMTP sender."""
    from libs.accounts.services.resend_mail_sender_service import ResendMailSender
    from libs.accounts.services.smtp_mail_sender_service import SmtpMailSender

    if settings.resend_api_key is not None:
        return ResendMailSender(settings)
    return SendGridMailSender(settings) if settings.sendgrid_api_key is not None else SmtpMailSender(settings)
