"""
@file     libs/accounts/services/link_check_service.py
@module   Session and credentials
@description
  Checks an invitation or reset link before the person uses it.
  In plain words: a link that is open, whose person is still there, gives a short flow value and the next step; everything else is one and the same answer.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/link_check_service.py
@lld-synced v0.1
@status   built
@story    US-LGN01-007
@subtask  ST-LGN01-007-BE-04
@contract C-LGN01-06
@owasp   A07 AC-SEC-LGN-01-07
"""
import hashlib
import re
import uuid
from collections.abc import Awaitable, Callable
from dataclasses import dataclass

from libs.accounts.enums.auth_link_enum import AuthLinkPurpose, AuthLinkState
from libs.accounts.errors.link_invalid_exception import LinkInvalidException
from libs.accounts.repositories.invitation_link.contract import InvitationLinkRepository
from libs.accounts.services.flow_value_service import FlowValueService
from libs.cache import RateLimitService
from libs.common import ClockService

CHECKS_PER_MINUTE = 20  # WV: link checks from one source in one minute
WINDOW_SECONDS = 60
TOKEN_FORM = re.compile(r"[A-Za-z0-9_-]{43,200}\Z", re.ASCII)
SET_PASSWORD, SET_UP_APP = "set_password", "set_up_app"
_PLAIN = re.compile(r"[^A-Za-z0-9._:@=-]")


@dataclass(frozen=True)
class LinkCheckResult:
    """The purpose of the link, the next step the screen shows and the short flow value for that step."""

    purpose: str
    next_step: str
    flow_value: str


class LinkCheckService:
    """
    @class LinkCheckService
    @story US-LGN01-007
    @subtask ST-LGN01-007-BE-04
    @contract C-LGN01-06
    @owasp A07 AC-SEC-LGN-01-07
    In plain words: `check_link` limits the calls from one source, looks the link up by the hash of the posted value and answers only for an open link of a person who is still
    there; an unknown, used, cancelled or expired link, a removed person and a malformed value are the same LinkInvalidException. Nothing is changed except the new flow value.
    @dependencies InvitationLinkRepository, FlowValueService, RateLimitService, ClockService, a person check
    Class RTM: US-LGN01-007 | ST-LGN01-007-BE-04 | C-LGN01-06 | A07 AC-SEC-LGN-01-07
    """

    def __init__(self, links: InvitationLinkRepository, person_ok: Callable[[uuid.UUID], Awaitable[bool]], flow: FlowValueService,
                 limiter: RateLimitService, clock: ClockService) -> None:
        self._links, self._person_ok, self._flow, self._limiter, self._clock = links, person_ok, flow, limiter, clock

    async def check_link(self, raw_token: object, source: str) -> LinkCheckResult:
        """
        @method LinkCheckService.check_link
        @story US-LGN01-007
        Step 1 limits by source (a store failure refuses, never allows); step 2 finds the link by hash and needs it open;
        step 3 needs the person still there; step 4 sets the flow value and gives the next step.
        """
        bucket = "linkcheck:" + (_PLAIN.sub("_", str(source))[:100] or "unknown")
        self._limiter.enforce(bucket, CHECKS_PER_MINUTE, WINDOW_SECONDS, fail_closed=True)
        if not isinstance(raw_token, str) or TOKEN_FORM.match(raw_token) is None:
            raise LinkInvalidException()
        link = await self._links.get_by_hash(hashlib.sha256(raw_token.encode("utf-8")).hexdigest())
        if link is None or AuthLinkState.of(link, self._clock.now_utc()) is not AuthLinkState.OPEN:
            raise LinkInvalidException()
        if not await self._person_ok(link.user_id):
            raise LinkInvalidException()
        purpose = AuthLinkPurpose(link.purpose)
        return LinkCheckResult(purpose.value, self.next_step_for(purpose), self._flow.issue(link.id, link.user_id, purpose.value))

    @staticmethod
    def next_step_for(purpose: AuthLinkPurpose) -> str:
        """
        @method LinkCheckService.next_step_for
        @story US-LGN01-007
        Invitation, password reset and both: set a password first; second-factor reset: set up the app.
        """
        return SET_UP_APP if purpose is AuthLinkPurpose.SECOND_FACTOR_RESET else SET_PASSWORD
