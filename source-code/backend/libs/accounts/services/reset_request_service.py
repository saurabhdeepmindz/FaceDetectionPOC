"""
@file     libs/accounts/services/reset_request_service.py
@module   Accounts
@description
  A person asks for a password or second-factor reset.
  In plain words: `request(username, kind, source)` gives the same answer for every username; for a real account it replaces the older open request and stores a new pending one for an approver. Nothing is sent to the person.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-010
@subtask  ST-LGN01-010-BE-03
@contract C-LGN01-10
@owasp   A07 AC-SEC-LGN-01-03
"""
import uuid
from collections.abc import Callable
from typing import Any

from libs.accounts.enums.reset_request_enum import ResetKind
from libs.accounts.models.reset_request_model import ResetRequestModel
from libs.common import ClockService, TenantScope

ACCEPTED = {"accepted": True}
REQUESTS_PER_MINUTE = 5
WINDOW_SECONDS = 60
ASKING_STATES = ("active", "locked")


class ResetRequestService:
    """
    @class ResetRequestService
    @story US-LGN01-010
    @subtask ST-LGN01-010-BE-03
    @contract C-LGN01-10
    @owasp A07 AC-SEC-LGN-01-03
    In plain words: one source may ask only a few times a minute (the limit refuses with 429 and answers nothing about accounts). A locked account may ask (a reset does not unlock);
    an invited one may not (it has no password to reset: the invitation is sent again instead). The answer is `{accepted: true}` in every case.
    @dependencies UnitOfWorkService, RateLimitService, AuthAuditService, ClockService
    Class RTM: US-LGN01-010 | ST-LGN01-010-BE-03 | C-LGN01-10 | A07 AC-SEC-LGN-01-03
    """

    def __init__(self, unit: Any, bound: Callable[[Any], tuple[Any, Any]], limiter: Any, audit: Any, clock: ClockService) -> None:
        self._unit, self._bound, self._limiter, self._audit, self._clock = unit, bound, limiter, audit, clock

    async def request(self, username: object, kind: object, source: str) -> dict[str, bool]:
        """Limits by source, then records a pending request when the account is real; always `ACCEPTED`."""
        self._limiter.enforce(f"reset-request:{source}", REQUESTS_PER_MINUTE, WINDOW_SECONDS, fail_closed=True)
        if not isinstance(username, str) or not username.strip():
            return dict(ACCEPTED)
        wanted = ResetKind(kind) if kind else ResetKind.PASSWORD
        found: list[Any] = []

        async def act(session: Any) -> None:
            asks, users = self._bound(session)
            person = await users.get_by_username(username)
            if person is None or person.status not in ASKING_STATES:
                return
            now = self._clock.now_utc()
            await asks.replace_open_for_user(person.id, now)
            await asks.add(ResetRequestModel(id=uuid.uuid4(), user_id=person.id, kind=wanted.value, state="pending", requested_at=now))
            found.append((person.id, person.tenant_id))

        await self._unit.run(TenantScope.platform_wide("reset-request"), [act])
        if found:
            await self._audit.record_reset_request(*found[0])
        return dict(ACCEPTED)
