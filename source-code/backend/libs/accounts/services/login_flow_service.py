"""
@file     libs/accounts/services/login_flow_service.py
@module   Access control
@description
  LoginFlowService: step 1 of the sign-in, the username and password check.
  In plain words: a wrong name, a wrong password and a locked account give the same refusal; a right pair gives a one-time step-one value and no session.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/login_flow_service.py
@lld-synced v0.1
@status   built
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-04
@contract C-LGN01-01
"""
import hashlib

from libs.accounts.enums.admin_role_enum import AdminRole
from libs.accounts.errors.invalid_credentials_exception import InvalidCredentialsException
from libs.accounts.repositories.admin_user.contract import AdminUserRepository
from libs.accounts.services.auth_audit_service import AuthAuditService
from libs.accounts.services.auth_settings_service import AuthSettingsService
from libs.accounts.services.failed_attempt_service import FailedAttemptService
from libs.accounts.services.password_hash_service import PasswordHashService
from libs.accounts.services.step_one_token_service import StepOneTokenService

CLIENT_LIMIT = 30
NAME_LIMIT = 5
WINDOW = 60
UNKNOWN_WINDOW = 86400


def digest(text: object) -> str:
    return hashlib.sha256(str(text).encode("utf-8")).hexdigest()[:32]


async def closed_reason(check, user: object) -> str | None:
    """Why a person with a right password may not go on: their account is disabled or their tenant is not active; None when nothing stops them."""
    if getattr(user, "status", None) == "disabled":
        return "account_disabled"
    return None if await tenant_is_open(check, user) else "tenant_closed"


async def tenant_is_open(check, user: object) -> bool:
    """True when no check is wired, the person is a platform person, or the check says the tenant is active."""
    return check is None or user.tenant_id is None or bool(await check(str(user.tenant_id)))


def role_scope(user: object) -> str:
    """The role name used as the label of the failed sign-in counter."""
    try:
        return AdminRole(int(user.role_code)).name.lower()
    except (TypeError, ValueError):
        return "unknown"


class LoginFlowService:
    """
    @class LoginFlowService
    @story US-LGN01-001
    @subtask ST-LGN01-001-BE-04
    @contract C-LGN01-01
    @owasp A07 AC-SEC-LGN-01-02
    In plain words: `start_sign_in(username, password, client)` returns the one-time step-one value or raises InvalidCredentialsException
    with the attempts left. The attempts-left figure of an unknown name comes from a counter kept per name, so it moves like a real one.
    @dependencies AdminUserRepository, PasswordHashService, StepOneTokenService, FailedAttemptService, AuthAuditService, AuthSettingsService, RateLimitService, CacheStorePort
    Class RTM: US-LGN01-001 | ST-LGN01-001-BE-04 | C-LGN01-01 | A07 AC-SEC-LGN-01-02
    """

    def __init__(self, users: AdminUserRepository, hasher: PasswordHashService, tokens: StepOneTokenService,
                 failed: FailedAttemptService, audit: AuthAuditService, settings: AuthSettingsService, limiter, store, tenant_open=None) -> None:
        self._tenant_open = tenant_open
        self._users, self._hasher, self._tokens, self._failed = users, hasher, tokens, failed
        self._audit, self._settings, self._limiter, self._store = audit, settings, limiter, store

    async def start_sign_in(self, username: str, password: str, client: str) -> str:
        """
        @method LoginFlowService.start_sign_in
        @story US-LGN01-001
        Limits by source and by name (429), finds the account, always spends the same hashing work, and answers.
        """
        name = username.strip()
        self._limiter.enforce("admin-login-src-" + digest(client), CLIENT_LIMIT, WINDOW, fail_closed=True)
        self._limiter.enforce("admin-login-name-" + digest(name.lower()), NAME_LIMIT, WINDOW, fail_closed=True)
        user = await self._users.get_by_username(name)
        right = self._hasher.verify(password, user.password_hash if user is not None else None)
        if user is None or not right or self._failed.is_locked(user):
            await self._refuse(user, name, locked=user is not None and self._failed.is_locked(user))
        if (why := await closed_reason(self._tenant_open, user)) is not None:
            await self._audit.record_sign_in(user.id, user.tenant_id, False, why, role_scope(user))
            raise InvalidCredentialsException(why, 0)
        await self._audit.record_sign_in(user.id, user.tenant_id, True, role_scope=role_scope(user))
        return self._tokens.issue(str(user.id))

    async def attempts_left_unknown(self, name: str) -> int:
        """@method LoginFlowService.attempts_left  The figure shown for a name with no account: counted per name, like a real account."""
        limit = (await self._settings.current())["lock_limit"]
        count, _ = self._store.incr("admin-unknown-" + digest(name.lower()), UNKNOWN_WINDOW)
        return max(0, limit - count)

    async def _refuse(self, user: object, name: str, locked: bool) -> None:
        if user is None:
            left, reason = await self.attempts_left_unknown(name), "unknown_user"
        elif locked:
            left, reason = 0, "locked"
        else:
            left, reason = (await self._failed.register_failure(user))["attempts_left"], "wrong_password"
        scope = role_scope(user) if user is not None else "unknown"
        await self._audit.record_sign_in(user.id if user is not None else None, user.tenant_id if user is not None else None,
                                         False, reason, scope)
        raise InvalidCredentialsException(reason, left)
