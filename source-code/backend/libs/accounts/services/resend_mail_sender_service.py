"""
@file     libs/accounts/services/resend_mail_sender_service.py
@module   Session and credentials
@description
  ResendMailSender: sends one prepared message through the Resend web service over HTTPS (port 443).
  In plain words: the same job as the SMTP sender for hosts that block outgoing mail ports; a failure carries no address, link or key.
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

ENDPOINT = "https://api.resend.com/emails"


class ResendMailSender:
    """
    @class ResendMailSender
    @story US-PLT01-003
    @subtask ST-PLT01-003-BE-06
    @contract C-PLT01-06
    @owasp A02 A05 AC-SEC-PLT-05-08
    In plain words: `await sender(headers, body)` posts the message (To and Subject from the headers, From from the setting) to Resend with the API key in the
    Authorization header. The sender address must belong to a domain verified in Resend. The key is read from the setting when needed and never put in an error.
    @dependencies SecuritySettings
    Class RTM: US-PLT01-003 | ST-PLT01-003-BE-06 | C-PLT01-06 | A02 A05 AC-SEC-PLT-05-08
    """

    def __init__(self, settings: SecuritySettings, endpoint: str = ENDPOINT) -> None:
        if settings.resend_api_key is None or not settings.smtp_from:
            raise ValueError("the Resend key and the sender address are needed")
        self._s, self._endpoint = settings, endpoint

    async def __call__(self, headers: dict[str, str], body: str) -> None:
        payload = {"from": self._s.smtp_from, "to": [headers["To"]], "subject": headers.get("Subject", ""), "text": body}
        try:
            await asyncio.to_thread(self._post, payload)
        except (OSError, urllib.error.URLError, KeyError) as error:
            raise MailNotSentError("the mail service did not take the message") from error

    def _post(self, payload: dict) -> None:
        request = urllib.request.Request(self._endpoint, data=json.dumps(payload).encode("utf-8"), method="POST",  # noqa: S310 (fixed https address)
                                         headers={"Authorization": "Bearer " + self._s.resend_api_key.get_secret_value(), "Content-Type": "application/json",
                                                  "User-Agent": "fdapi-mail/0.1"})
        with urllib.request.urlopen(request, timeout=self._s.outside_call_timeout_seconds) as reply:  # noqa: S310  # nosec B310 (the address is a fixed https constant; only tests pass another)
            if reply.status != 200:
                raise OSError("not accepted")
