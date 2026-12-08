"""
@file     libs/accounts/services/password_service.py
@module   Session and credentials
@description
  Password flows: set through a link, reset request with the same answer always, change with the old password.
  In plain words: the rules of the password policy apply to every way of setting a password; a reset request never says whether the account exists.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/services/password_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014, US-SEC01-016
@subtask  ST-SEC01-014-BE-08
@owasp   A07 AC-SEC-PLT-37
"""
import uuid
from collections.abc import Awaitable, Callable
from typing import Any

from libs.accounts.policies.password_policy import HISTORY_SIZE, PasswordPolicy
from libs.accounts.repositories.password_history.contract import PasswordHistoryRepository
from libs.accounts.repositories.user.contract import UserRepository
from libs.accounts.services.invitation_link_service import REFUSAL_HINT, InvitationLinkService
from libs.accounts.services.password_hash_service import PasswordHashService
from libs.common import ClockService, UnauthorizedException

ACCEPTED = {"accepted": True}  # the only answer of a reset request
RESET = "reset"


class PasswordService:
    """
    @class PasswordService
    @story US-SEC01-014, US-SEC01-016
    @subtask ST-SEC01-014-BE-08
    @owasp A07 AC-SEC-PLT-37
    In plain words: set a password through a link, ask for a reset (same answer always), change it with the old one.
    @dependencies InvitationLinkService.issue, PasswordPolicy.check, PasswordHashService, UserRepository, PasswordHistoryRepository
    Class RTM: US-SEC01-014, US-SEC01-016 | ST-SEC01-014-BE-08 | no contract | A07 AC-SEC-PLT-37
    """

    def __init__(self, users: UserRepository, history: PasswordHistoryRepository, links: InvitationLinkService,
                 policy: PasswordPolicy, hasher: PasswordHashService, clock: ClockService,
                 deliver: Callable[[Any, str], Awaitable[None]]) -> None:
        self._users, self._history, self._links = users, history, links
        self._policy, self._hasher, self._clock, self._deliver = policy, hasher, clock, deliver

    async def set_password(self, link_token: str, new_password: str) -> None:
        """
        @method PasswordService.set_password
        @story US-SEC01-014
        The link is looked at first, the password rules are applied, and only then the link is used up, so a refused
        password does not cost the link. A bad link is the one UnauthorizedException; nothing is saved.
        """
        link = await self._links.peek(link_token)
        user = await self._users.get(link.user_id)
        if user is None:
            raise UnauthorizedException(REFUSAL_HINT)
        await self._check(user, new_password, [user.password_hash])
        await self._links.consume(link_token)
        await self._save(user, new_password)

    async def request_reset(self, username: object) -> dict:
        """
        @method PasswordService.request_reset
        @story US-SEC01-014
        Always returns `ACCEPTED`. A link is issued and handed to `deliver` only when the account exists and is active.
        """
        user = await self._users.get_by_username(username) if isinstance(username, str) and username.strip() else None
        if user is not None and user.status == "active":
            await self._deliver(user, await self._links.issue(user.id, RESET))
        return dict(ACCEPTED)

    async def change_password(self, user_id: uuid.UUID, old: str, new: str) -> None:
        """
        @method PasswordService.change_password
        @story US-SEC01-014
        Needs the old password; an unknown account and a wrong old password are the same refusal.
        """
        user = await self._users.get(user_id)
        if not self._hasher.verify(old, user.password_hash if user is not None else None) or user is None:
            raise UnauthorizedException(REFUSAL_HINT)
        await self._check(user, new, [user.password_hash])
        await self._save(user, new)

    async def check_new_password(self, user: Any, new_password: str) -> None:
        """
        @method PasswordService.check_new_password
        @story US-LGN01-008
        The rules for a new password of this person (length, user name, common list, the current and the last five); raises INVALID_REQUEST naming the rule. Nothing is saved.
        """
        await self._check(user, new_password, [user.password_hash])

    async def store_new_password(self, user: Any, new_password: str) -> None:
        """
        @method PasswordService.store_new_password
        @story US-LGN01-008
        Stores the hash of the new password and keeps the one it replaces in the history. The password itself is not kept.
        """
        await self._save(user, new_password)

    async def _check(self, user: Any, new_password: str, extra: list[str]) -> None:
        recent = await self._history.last_hashes(user.id, HISTORY_SIZE)
        self._policy.check(new_password, [*extra, *recent], user.username)

    async def _save(self, user: Any, new_password: str) -> None:
        hashed = self._hasher.hash(new_password)
        if user.password_hash and user.password_hash not in await self._history.last_hashes(user.id, HISTORY_SIZE):
            await self._history.add(user.id, user.password_hash)  # the one being replaced counts as used
        await self._users.set_password(user.id, hashed, self._clock.now_utc())
        await self._history.add(user.id, hashed)
