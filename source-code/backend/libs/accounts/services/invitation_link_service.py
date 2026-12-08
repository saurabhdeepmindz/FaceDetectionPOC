"""
@file     libs/accounts/services/invitation_link_service.py
@module   Session and credentials
@description
  Issues and uses reset and invitation links: stored hashed, 7 days, one use, a new link cancels the earlier one.
  In plain words: a link token is random and long, only its hash is kept; it works once within 7 days; every refusal looks the same.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/services/invitation_link_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-07
@owasp   A07 AC-SEC-PLT-37
"""
import hashlib
import re
import uuid

from libs.accounts.models.invitation_link_model import PURPOSES, InvitationLinkModel
from libs.accounts.repositories.invitation_link.contract import InvitationLinkRepository
from libs.common import ClockService, SecureTokenService, UnauthorizedException

LINK_DAYS = 7  # T-D8
TOKEN_FORM = re.compile(r"[A-Za-z0-9_-]{43,200}")
REFUSAL_HINT = "The link is not valid or has expired."


class InvitationLinkService:
    """
    @class InvitationLinkService
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-07
    @owasp A07 AC-SEC-PLT-37
    In plain words: issue a link (the earlier open one is cancelled) and consume it once.
    @dependencies ClockService.add_days, InvitationLinkRepository, SecureTokenService
    Class RTM: US-SEC01-014 | ST-SEC01-014-BE-07 | no contract | A07 AC-SEC-PLT-37
    """

    def __init__(self, repo: InvitationLinkRepository, tokens: SecureTokenService, clock: ClockService) -> None:
        self._repo, self._tokens, self._clock = repo, tokens, clock

    async def issue(self, user_id: uuid.UUID, purpose: str) -> str:
        """
        @method InvitationLinkService.issue
        @story US-SEC01-014
        Cancels the user's earlier open links, stores the hash of a new token that expires in 7 days, and returns
        the token itself once (it goes into the e-mail and is not stored).
        """
        if purpose not in PURPOSES:
            raise ValueError("purpose must be one of " + ", ".join(PURPOSES))
        now = self._clock.now_utc()
        await self._repo.cancel_open(user_id, now)
        raw = self._tokens.new_token()
        await self._repo.add(InvitationLinkModel(
            id=uuid.uuid4(), user_id=user_id, purpose=purpose, token_hash=_hash(raw),
            expires_at=self._clock.add_days(now, LINK_DAYS), created_at=now))
        return raw

    async def cancel_open(self, user_id: uuid.UUID) -> int:
        """
        @method InvitationLinkService.cancel_open
        @story US-PLT01-002
        Cancels every open link of the user without issuing a new one; returns how many were open.
        """
        return await self._repo.cancel_open(user_id, self._clock.now_utc())

    async def peek(self, raw_token: str) -> InvitationLinkModel:
        """
        @method InvitationLinkService.peek
        @story US-SEC01-014
        As `consume` but nothing is marked: returns the link when it is open, otherwise the same refusal. Lets a flow
        check the password rules before it uses the link up.
        """
        if not isinstance(raw_token, str) or TOKEN_FORM.fullmatch(raw_token) is None:
            raise UnauthorizedException(REFUSAL_HINT)
        link = await self._repo.get_by_hash(_hash(raw_token))
        if link is None or link.used_at is not None or link.cancelled_at is not None or link.expires_at <= self._clock.now_utc():
            raise UnauthorizedException(REFUSAL_HINT)
        return link

    async def consume(self, raw_token: str) -> InvitationLinkModel:
        """
        @method InvitationLinkService.consume
        @story US-SEC01-014
        Returns the link when it is open; marks it used in the same step. Unknown, malformed, used, cancelled and
        expired links all raise the same UnauthorizedException, so the answer does not say why.
        """
        if not isinstance(raw_token, str) or TOKEN_FORM.fullmatch(raw_token) is None:
            raise UnauthorizedException(REFUSAL_HINT)
        now = self._clock.now_utc()
        link = await self._repo.get_by_hash(_hash(raw_token))
        if link is None or link.used_at is not None or link.cancelled_at is not None or link.expires_at <= now:
            raise UnauthorizedException(REFUSAL_HINT)
        if not await self._repo.mark_used(link.id, now):
            raise UnauthorizedException(REFUSAL_HINT)
        return link


def _hash(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()
