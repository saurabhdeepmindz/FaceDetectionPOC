"""
@file     libs/accounts/services/sign_in_service.py
@module   Session and credentials
@description
  The sign-in flow: rate limit, one refusal for an unknown name, a wrong password and a locked account, the lock after 5 wrong tries, the second proof for roles that need it, and a new session.
  In plain words: every failed sign-in looks the same and takes the same work; only a right password on an open account goes on.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/services/sign_in_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-016, US-SEC01-014, US-SEC01-015
@subtask  ST-SEC01-016-BE-06
@owasp   A07 AC-SEC-PLT-39
"""

import hashlib
import re
import uuid

from libs.accounts.policies.account_lock_policy import AccountLockPolicy
from libs.accounts.policies.mfa_requirement_policy import MfaRequirementPolicy
from libs.accounts.repositories.user import UserRepository
from libs.accounts.services.mfa_service import MfaService
from libs.accounts.services.password_hash_service import PasswordHashService
from libs.accounts.services.session_service import SessionService
from libs.audit import AuditAction
from libs.cache import ChallengeCacheService, RateLimitService
from libs.common import ClockService, SecureTokenService, UnauthorizedException
from libs.observability import MetricsService

NAME_LIMIT = 5
CLIENT_LIMIT = 30
MFA_LIMIT = 10
WINDOW = 60
MAX_NAME = 254
CLIENT_FORM = re.compile(r"[A-Za-z0-9._:@=-]{1,100}\Z", re.ASCII)
REFUSED = "sign_in_refused"


class SignInService:
    """
    @class SignInService
    @story US-SEC01-016, US-SEC01-014, US-SEC01-015
    @subtask ST-SEC01-016-BE-06
    @owasp A07 AC-SEC-PLT-39
    In plain words: `sign_in` returns `{"outcome": "signed_in", "session": ...}` or `{"outcome": "mfa_required",
    "challenge_id": ...}`, or raises the one `UnauthorizedException`; `complete_mfa` takes the challenge once and checks the
    code; `sign_out` ends the session. The limits answer 429 (or 503 when the store is down) the same for every name.
    @dependencies AccountLockPolicy, AuditService.record, ChallengeCacheService, MetricsService, MfaRequirementPolicy, MfaService,
    PasswordHashService, RateLimitService, SessionService
    Class RTM: US-SEC01-016, US-SEC01-014, US-SEC01-015 | ST-SEC01-016-BE-06 | no contract | A07 AC-SEC-PLT-39
    """

    def __init__(self, users: UserRepository, hasher: PasswordHashService, lock: AccountLockPolicy, sessions: SessionService,
                 mfa_policy: MfaRequirementPolicy, mfa: MfaService, challenges: ChallengeCacheService, limiter: RateLimitService,
                 audit, metrics: MetricsService, tokens: SecureTokenService, clock: ClockService) -> None:
        self._users, self._hasher, self._lock, self._sessions = users, hasher, lock, sessions
        self._mfa_policy, self._mfa, self._challenges, self._limiter = mfa_policy, mfa, challenges, limiter
        self._audit, self._metrics, self._tokens, self._clock = audit, metrics, tokens, clock

    async def sign_in(self, username: object, password: object, client: object) -> dict:
        """
        @method SignInService.sign_in
        @story US-SEC01-016, US-SEC01-014, US-SEC01-015
        Steps: limits (fail closed); find the user; always one password check (a dummy one for an unknown name); a locked
        or wrong try is counted and refused with the one message; a role that needs a second proof gets a challenge; others get a session.
        """
        where, name = _client(client), _name(username)
        digest = hashlib.sha256((name or "").lower().encode("utf-8")).hexdigest()[:32]
        self._limiter.enforce(f"signin:{digest}:{where}", NAME_LIMIT, WINDOW, fail_closed=True)
        self._limiter.enforce(f"signin-client:{where}", CLIENT_LIMIT, WINDOW, fail_closed=True)
        user = await self._users.get_by_username(name) if name else None
        right = self._hasher.verify(password if isinstance(password, str) else "", user.password_hash if user else None)
        if user is None or not right or self._lock.is_locked(user) or user.status != "active":
            await self._refuse(user, digest, "unknown" if user is None else "wrong_or_locked")
        await self._lock.register_success(user)
        if self._mfa_policy.is_required(user.role_code):
            challenge = self._tokens.new_token()
            self._challenges.put(challenge, str(user.id))
            await self._record(user, "second_proof_needed", {})
            return {"outcome": "mfa_required", "challenge_id": challenge}
        session = await self._sessions.create(user.id, where)
        await self._record(user, "success", {})
        return {"outcome": "signed_in", "session": session}

    async def complete_mfa(self, challenge_id: object, code: object, client: object) -> dict:
        """
        @method SignInService.complete_mfa
        @story US-SEC01-016, US-SEC01-014, US-SEC01-015
        The challenge is taken (read and deleted in one step), so a wrong code needs a new sign-in; the code is checked once;
        a refusal counts toward the lock; a success makes a new session.
        """
        where = _client(client)
        self._limiter.enforce(f"mfa:{where}", MFA_LIMIT, WINDOW, fail_closed=True)
        raw = self._challenges.take(challenge_id) if isinstance(challenge_id, str) else None
        user = await self._users.get(uuid.UUID(raw)) if raw else None
        right = user is not None and not self._lock.is_locked(user) and await self._mfa.verify(user.id, code)
        if not right:
            await self._refuse(user, "-", "second_proof")
        session = await self._sessions.create(user.id, where)
        await self._record(user, "success", {"second_proof": True})
        return {"outcome": "signed_in", "session": session}

    async def sign_out(self, session_id: uuid.UUID) -> None:
        """
        @method SignInService.sign_out
        @story US-SEC01-016, US-SEC01-014, US-SEC01-015
        The server ends the session; later calls with its values are refused.
        """
        await self._sessions.revoke(session_id)

    async def _refuse(self, user: object, digest: str, reason: str) -> None:
        """Counts the failure, audits it (never the typed name or password) and raises the one refusal."""
        locked_now = False
        if user is not None and not self._lock.is_locked(user):
            locked_now = await self._lock.register_failure(user)
        self._metrics.count_failed_sign_in(str(user.role_code) if user is not None else "unknown")
        await self._audit.record(actor=None, action=AuditAction.SIGN_IN, target=str(user.id) if user is not None else None,
                                 result="failure", tenant_id=_tenant(user), details={"reason": reason, "name_hash": digest})
        if locked_now:
            await self._audit.record(actor=None, action=AuditAction.LOCK, target=str(user.id), result="success",
                                     tenant_id=_tenant(user), details={})
        raise UnauthorizedException(REFUSED)

    async def _record(self, user: object, result: str, details: dict) -> None:
        await self._audit.record(actor=str(user.id), action=AuditAction.SIGN_IN, target=str(user.id), result=result,
                                 tenant_id=_tenant(user), details=details)


def _name(value: object) -> str | None:
    return value.strip() if isinstance(value, str) and 0 < len(value.strip()) <= MAX_NAME else None


def _client(value: object) -> str:
    """The address as it is when plain, else a hash of it, so a hostile text never becomes a bucket name."""
    if isinstance(value, str) and CLIENT_FORM.match(value):
        return value
    return "h:" + hashlib.sha256(str(value).encode("utf-8", "replace")).hexdigest()[:24]


def _tenant(user: object) -> uuid.UUID | None:
    raw = getattr(user, "tenant_id", None)
    return uuid.UUID(str(raw)) if raw else None
