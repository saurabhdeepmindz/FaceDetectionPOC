"""
@file     libs/accounts/services/smtp_mail_sender_service.py
@module   Session and credentials
@description
  SmtpMailSender.
  In plain words: sends one prepared message (headers and body) through the mail server named in the settings, with the set time limit; a failure is raised with no address and no link in it, so the retry policy of the mail step decides what happens next.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-003
@subtask  ST-PLT01-003-BE-06
@contract C-PLT01-06
@owasp   A02 A05 AC-SEC-PLT-05-08
"""
import asyncio
import smtplib
from email.message import EmailMessage

from config.security_settings import SecuritySettings


class MailNotSentError(Exception):
    """The mail server did not take the message; carries no address, link or server detail."""


class SmtpMailSender:
    """
    @class SmtpMailSender
    @story US-PLT01-003
    @subtask ST-PLT01-003-BE-06
    @contract C-PLT01-06
    @owasp A02 A05 AC-SEC-PLT-05-08
    In plain words: `SmtpMailSender(settings)` is the sender function of the mail step (CD-12): `await sender(headers, body)`. The connection is encrypted with
    STARTTLS unless the setting turns it off (local test servers only); the password is read from the setting when needed and never kept in the text of an error.
    @dependencies SecuritySettings
    Class RTM: US-PLT01-003 | ST-PLT01-003-BE-06 | C-PLT01-06 | A02 A05 AC-SEC-PLT-05-08
    """

    def __init__(self, settings: SecuritySettings) -> None:
        if not settings.smtp_host or not settings.smtp_from:
            raise ValueError("the mail host and the sender address are needed")
        self._s = settings

    async def __call__(self, headers: dict[str, str], body: str) -> None:
        message = EmailMessage()
        message["From"] = self._s.smtp_from
        for name, value in headers.items():
            message[name] = value
        message.set_content(body)
        try:
            await asyncio.to_thread(self._deliver, message)
        except (OSError, smtplib.SMTPException) as error:
            raise MailNotSentError("the mail server did not take the message") from error

    def _deliver(self, message: EmailMessage) -> None:
        s = self._s
        with smtplib.SMTP(s.smtp_host, s.smtp_port, timeout=s.outside_call_timeout_seconds) as server:
            if s.smtp_starttls:
                server.starttls()
            if s.smtp_username and s.smtp_password is not None:
                server.login(s.smtp_username, s.smtp_password.get_secret_value())
            server.send_message(message)
