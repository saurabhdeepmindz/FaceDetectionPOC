"""
@file     apps/admin_api/composition/mail_composition.py
@module   Admin API
@description
  Builds the mail functions the routes use.
  In plain words: `MailComposition(settings)` gives `invitation_sender` (email, link value -> sent yes or no) from the mail settings; with no mail host or console address set it gives a sender that says no and logs one plain line, so a tenant is still saved and the screen shows the invitation was not sent.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-003
@subtask  ST-PLT01-003-BE-07
@contract C-PLT01-06
@owasp   A05 AC-SEC-PLT-05-08
"""
import logging
from typing import Any

from config.security_settings import SecuritySettings
from libs.accounts import InvitationMailService, make_mail_sender
from libs.common import MailHeaderService

RESET_SUBJECT = "Choose a new password"
WHAT = {"password": "choose a new password", "second_factor": "register your authenticator app again", "both": "choose a new password and register your authenticator app again"}
SUBJECTS = {"password": RESET_SUBJECT, "second_factor": "Register your app again", "both": "Choose a new password and register your app again"}
log = logging.getLogger(__name__)


class MailComposition:
    """
    @class MailComposition
    @story US-PLT01-003
    @subtask ST-PLT01-003-BE-07
    @contract C-PLT01-06
    @owasp A05 AC-SEC-PLT-05-08
    In plain words: one place that turns the mail settings into the sender used by the tenant and sign-in routes (CD-12).
    @dependencies SecuritySettings, InvitationMailService, make_mail_sender
    Class RTM: US-PLT01-003 | ST-PLT01-003-BE-07 | C-PLT01-06 | A05 AC-SEC-PLT-05-08
    """

    def __init__(self, settings: SecuritySettings, sender: Any = None) -> None:
        self._settings, self._sender = settings, sender

    @property
    def configured(self) -> bool:
        """True when the mail host, the sender address and the console address are all set."""
        s = self._settings
        return bool((s.smtp_host or s.sendgrid_api_key or s.resend_api_key) and s.smtp_from and s.console_base_url)

    def mail_service(self) -> InvitationMailService | None:
        """The invitation mail step, or None when mail is not set up."""
        if not self.configured:
            return None
        s = self._settings
        return InvitationMailService(
            self._sender or make_mail_sender(s), MailHeaderService(), str(s.console_base_url), timeout_seconds=s.outside_call_timeout_seconds,
            extra_tries=min(max(s.outside_call_tries - 1, 0), 3), base_wait_seconds=s.outside_call_base_wait_seconds)

    async def invitation_sender(self, email: str, raw_token: str) -> bool:
        """Sends the invitation link; False when mail is not set up or did not go."""
        service = self.mail_service()
        if service is None:
            log.warning("invitation mail not sent: the mail settings are not set")
            return False
        return await service.send_link(email, raw_token)

    async def approved_reset_sender(self, user: Any, raw_token: str, kind: str) -> bool:
        """
        Sends the one-time link of an approved reset to the address held on the account. True when the mail went; False when mail is not set up or failed
        (the approval is then undone, so the request stays open). Nothing but a plain line is logged.
        """
        if not self.configured:
            log.warning("approved reset mail not sent: the mail settings are not set")
            return False
        try:
            what = WHAT.get(kind, WHAT["password"])
            body = f"An administrator approved your request. Open this link within 7 days to {what}: {str(self._settings.console_base_url).rstrip('/')}/set-password?token={raw_token}" + chr(10) + "If you did not ask for this, ignore the message."
            await (self._sender or make_mail_sender(self._settings))(MailHeaderService().build(str(user.username), SUBJECTS.get(kind, RESET_SUBJECT)), body)
        except Exception:  # noqa: BLE001
            log.warning("approved reset mail not sent")
            return False
        return True

    @staticmethod
    def kind_of(user: Any) -> str:
        """Which line of the recovery notice applies: platform (10001, 10002), tenant_admin (20001) or tenant_user."""
        code = str(getattr(user, "role_code", ""))
        return "platform" if code in ("10001", "10002") else "tenant_admin" if code == "20001" else "tenant_user"

    async def locked_notice_sender(self, user: Any) -> None:
        """
        Mails the recovery notice when an account locks (US-LGN01-017): a link to the page that names who unlocks. The link holds only the kind of
        account, no name and no token. Nothing is raised and nothing is returned; a mail that cannot go changes neither the lock nor the sign-in answer.
        """
        if not self.configured:
            log.warning("recovery notice not sent: the mail settings are not set")
            return
        try:
            headers = MailHeaderService().build(str(user.username), "Your account is locked")
            link = f"{str(self._settings.console_base_url).rstrip('/')}/account-locked?who={self.kind_of(user)}"
            body = f"Your account was locked after too many wrong sign-in attempts. Open this page to see who unlocks it: {link}\nIf this was not you, tell the person who unlocks it."
            await (self._sender or make_mail_sender(self._settings))(headers, body)
        except Exception:  # noqa: BLE001
            log.warning("recovery notice not sent")

    async def reset_deliver(self, user: Any, raw_token: str) -> None:
        """
        Sends the password reset link to the account's address. Nothing is raised and nothing is returned, so the reply of a reset request
        is the same whether the mail went or not (no account can be found out from it).
        """
        if not self.configured:
            log.warning("reset mail not sent: the mail settings are not set")
            return
        try:
            headers = MailHeaderService().build(str(user.username), RESET_SUBJECT)
            body = f"Open this link within 7 days to choose a new password: {str(self._settings.console_base_url).rstrip('/')}/set-password?token={raw_token}\nIf you did not ask for this, ignore the message."
            await (self._sender or make_mail_sender(self._settings))(headers, body)
        except Exception:  # noqa: BLE001
            log.warning("reset mail not sent")
