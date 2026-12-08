"""
@file     libs/accounts/services/session_service.py
@module   Session and credentials
@description
  Session life: create, validate (idle 15 min, access 15 min), rotate refresh (8 h), revoke.
  In plain words: stores only hashes of the two random values; refuses idle, old, reused or signed-out sessions.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/services/session_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-015, US-SEC01-001
@subtask  ST-SEC01-015-BE-03
"""
import hashlib
import uuid
from datetime import timedelta

from libs.accounts.models.admin_session_model import AdminSessionModel
from libs.accounts.policies.session_time_policy import SessionTimePolicy
from libs.accounts.repositories.session.contract import SessionRepository
from libs.common import ClockService, SecureTokenService, UnauthorizedException

IDLE = timedelta(minutes=15)
ACCESS = timedelta(minutes=15)
REFRESH = timedelta(hours=8)


class SessionService:
    """
    @class SessionService
    @story US-SEC01-015, US-SEC01-001
    @subtask ST-SEC01-015-BE-03
    @owasp A07 AC-SEC-PLT-38
    In plain words: Session and credentials: session life, refresh rotation and cookies.
    @dependencies SecureTokenService, SessionRepository.insert, SessionRepository.revoke, SessionRepository.rotate, SessionTimePolicy, SessionTimePolicy.is_refresh_expired
    Class RTM: US-SEC01-015, US-SEC01-001 | ST-SEC01-015-BE-03 | no contract | A07 AC-SEC-PLT-38
    """

    def __init__(self, repo: SessionRepository, tokens: SecureTokenService,
                 policy: SessionTimePolicy, clock: ClockService) -> None:
        self._repo, self._tokens, self._policy, self._clock = repo, tokens, policy, clock

    async def create(self, user: uuid.UUID, client: str | None = None) -> dict:
        """
        @method SessionService.create
        @story US-SEC01-015, US-SEC01-001
        New access and refresh values; only their hashes and the three expiry times are stored.
        `client` is accepted for the caller's record; it is not stored here.
        """
        now = self._clock.now_utc()
        access, refresh = self._tokens.new_token(), self._tokens.new_token()
        row = AdminSessionModel(
            id=uuid.uuid4(), user_id=user, access_hash=_hash(access), refresh_hash=_hash(refresh),
            created_at=now, last_seen_at=now, idle_expires_at=now + IDLE,
            access_expires_at=now + ACCESS, refresh_expires_at=now + REFRESH)
        saved = await self._repo.insert(row)
        return {"session_id": saved.id, "user_id": user, "access": access, "refresh": refresh}

    async def validate(self, access_token: str) -> AdminSessionModel:
        """
        @method SessionService.validate
        @story US-SEC01-015, US-SEC01-001
        Returns the live session or raises UnauthorizedException; a good call moves `last_seen`.
        """
        now = self._clock.now_utc()
        row = await self._repo.get_by_access_hash(_hash(str(access_token)))
        if row is None or row.revoked_at is not None:
            raise UnauthorizedException("session unknown or ended")
        if now > row.access_expires_at or now > row.idle_expires_at:
            raise UnauthorizedException("session expired")
        if self._policy.is_idle_expired(now, row.last_seen_at):
            raise UnauthorizedException("session idle")
        await self._repo.touch(row.id, now, now + IDLE)
        row.last_seen_at = now
        return row

    async def rotate(self, refresh_token: str) -> dict:
        """
        @method SessionService.rotate
        @story US-SEC01-015, US-SEC01-001
        Swaps in new values; a reused old refresh value ends the whole session.
        """
        now = self._clock.now_utc()
        given = _hash(str(refresh_token))
        row = await self._repo.get_by_refresh_hash(given)
        if row is None or row.revoked_at is not None:
            raise UnauthorizedException("refresh unknown or ended")
        if given != row.refresh_hash:
            await self._repo.revoke(row.id, now)
            raise UnauthorizedException("refresh value reused")
        if self._policy.is_refresh_expired(now, row.created_at):
            raise UnauthorizedException("refresh expired")
        return await self._swap(row, now)

    async def find_by_refresh(self, refresh_token: str) -> AdminSessionModel | None:
        """
        @method SessionService.find_by_refresh
        @story US-LGN01-004
        The session a refresh value belongs to (the current or the one before it), or None. Nothing is changed.
        """
        return await self._repo.get_by_refresh_hash(_hash(str(refresh_token)))

    async def revoke(self, session_id: uuid.UUID) -> None:
        """
        @method SessionService.revoke
        @story US-SEC01-015, US-SEC01-001
        Sign-out: the server ends the session; later calls are refused.
        """
        await self._repo.revoke(session_id, self._clock.now_utc())

    async def _swap(self, row: AdminSessionModel, now) -> dict:
        access, refresh = self._tokens.new_token(), self._tokens.new_token()
        done = await self._repo.rotate(row.id, _hash(access), _hash(refresh), now + ACCESS)
        if not done:
            raise UnauthorizedException("session ended")
        await self._repo.touch(row.id, now, now + IDLE)
        return {"session_id": row.id, "user_id": row.user_id, "access": access, "refresh": refresh}


def _hash(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()
