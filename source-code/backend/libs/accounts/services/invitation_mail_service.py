"""
@file     libs/accounts/services/invitation_mail_service.py
@module   Session and credentials
@description
  InvitationMailService.
  In plain words: sends the invitation link to the address on the account, with a time limit and a few growing retries; a failure gives False and no inner detail.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/libs/accounts/services/invitation_mail_service.py
@lld-synced v0.1
@status   built
@story    US-PLT01-003
@subtask  ST-PLT01-003-BE-05
@contract C-PLT01-06
"""
import asyncio
import logging
from collections.abc import Awaitable, Callable

from libs.common import InvalidRequestException, MailHeaderService

Sender = Callable[[dict[str, str], str], Awaitable[None]]
SUBJECT = "Set up your administrator account"
log = logging.getLogger(__name__)
shown = logging.getLogger("uvicorn.error")  # the server log that always shows lines of level info


class InvitationMailService:
    """
    @class InvitationMailService
    @story US-PLT01-003
    @subtask ST-PLT01-003-BE-05
    @contract C-PLT01-06
    @owasp A05 AC-SEC-PLT-05-08
    In plain words: `send_link(to, token)` builds the headers through MailHeaderService (one plain address, no line breaks), puts the link in the body,
    and hands the message to the sender (the mail service, CD-12) within `timeout_seconds`; up to `extra_tries` more tries wait longer each time.
    It returns True or False. The link is never logged, and a failure names no inner detail.
    @dependencies MailHeaderService
    Class RTM: US-PLT01-003 | ST-PLT01-003-BE-05 | C-PLT01-06 | A05 AC-SEC-PLT-05-08
    """

    def __init__(self, sender: Sender, headers: MailHeaderService, link_base: str, timeout_seconds: float = 5.0, extra_tries: int = 2,
                 base_wait_seconds: float = 0.5, sleep: Callable[[float], Awaitable[None]] = asyncio.sleep) -> None:
        if not link_base or timeout_seconds <= 0 or not 0 <= extra_tries <= 3:
            raise ValueError("link base, time limit and tries are needed")
        self._sender, self._headers, self._base = sender, headers, link_base.rstrip("/")
        self._timeout, self._tries, self._wait, self._sleep = timeout_seconds, extra_tries + 1, base_wait_seconds, sleep
        self._last = "none"

    async def send_link(self, to: str, raw_token: str) -> bool:
        try:
            headers = self._headers.build(to, SUBJECT)
        except InvalidRequestException:
            log.warning("invitation mail not sent: the address is not a single plain address")
            return False
        body = f"Open this link within 7 days to set your password: {self._base}/set-password?token={raw_token}\nIf you did not expect this, ignore the message."
        for attempt in range(self._tries):
            if await self._try_once(headers, body):
                shown.info("invitation mail sent (try %d of %d)", attempt + 1, self._tries)
                return True
            if attempt + 1 < self._tries:
                await self._sleep(self._wait * 2**attempt)
        log.warning("invitation mail not sent: the mail service did not take it after %d tries (last problem: %s)", self._tries, self._last)
        return False

    async def _try_once(self, headers: dict[str, str], body: str) -> bool:
        try:
            await asyncio.wait_for(self._sender(headers, body), self._timeout)
        except Exception as error:  # noqa: BLE001
            self._last = "no answer in time" if isinstance(error, TimeoutError) else type(error.__cause__ or error).__name__  # the kind only, never the text
            return False
        return True
