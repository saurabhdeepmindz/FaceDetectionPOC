"""
@file     libs/accounts/services/code_step_service.py
@module   Access control
@description
  CodeStepService: step 2 of the sign-in, the six-digit code check and the session.
  In plain words: a session is made only after the one-time step-one value and a right, unused code; for a locked account every answer is the generic refusal.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/code_step_service.py
@lld-synced v0.1
@status   built
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-03
@contract C-LGN01-02
"""
import uuid

from libs.accounts.enums.admin_role_enum import AdminRole
from libs.accounts.errors.invalid_code_exception import InvalidCodeException
from libs.accounts.errors.invalid_credentials_exception import InvalidCredentialsException
from libs.accounts.policies.return_path_policy import ReturnPathPolicy
from libs.accounts.repositories.admin_user.contract import AdminUserRepository
from libs.accounts.services.accepted_code_service import AcceptedCodeService
from libs.accounts.services.auth_audit_service import AuthAuditService
from libs.accounts.services.failed_attempt_service import FailedAttemptService
from libs.accounts.services.login_flow_service import closed_reason, digest, role_scope
from libs.accounts.services.mfa_service import MfaService
from libs.accounts.services.session_issue_service import SessionIssueService
from libs.accounts.services.step_one_token_service import StepOneTokenService
from libs.common import ForbiddenException, UnauthorizedException

CLIENT_LIMIT = 10
WINDOW = 60


class CodeStepService:
    """
    @class CodeStepService
    @story US-LGN01-002
    @subtask ST-LGN01-002-BE-03
    @contract C-LGN01-02
    @owasp A07 AC-SEC-LGN-01-04
    In plain words: `verify_and_sign_in` returns {user_id, role, redirect_to, session} or raises; the step-one value is used up at the first look.
    @dependencies StepOneTokenService, AdminUserRepository, MfaService, AcceptedCodeService, FailedAttemptService, SessionIssueService, ReturnPathPolicy, AuthAuditService, RateLimitService
    Class RTM: US-LGN01-002 | ST-LGN01-002-BE-03 | C-LGN01-02 | A07 AC-SEC-LGN-01-04
    """

    def __init__(self, tokens: StepOneTokenService, users: AdminUserRepository, mfa: MfaService, accepted: AcceptedCodeService,
                 failed: FailedAttemptService, issuer: SessionIssueService, paths: ReturnPathPolicy, audit: AuthAuditService, limiter, tenant_open=None) -> None:
        self._tenant_open = tenant_open
        self._tokens, self._users, self._mfa, self._accepted = tokens, users, mfa, accepted
        self._failed, self._issuer, self._paths, self._audit, self._limiter = failed, issuer, paths, audit, limiter

    async def verify_and_sign_in(self, step_one: object, code: str, return_to: str | None, client: str,
                                 previous_session_id: uuid.UUID | None = None) -> dict:
        """
        @method CodeStepService.verify_and_sign_in
        @story US-LGN01-002
        Limit, step-one value, locked check, used-code check, code check, then the session, the role page and the audit.
        """
        self._limiter.enforce("admin-code-src-" + digest(client), CLIENT_LIMIT, WINDOW, fail_closed=True)
        user = await self._owner_of(step_one)
        if self._failed.is_locked(user):
            await self._audit.record_sign_in(user.id, user.tenant_id, False, "locked", role_scope(user))
            raise InvalidCredentialsException("locked", 0)
        if (why := await closed_reason(self._tenant_open, user)) is not None:
            await self._audit.record_sign_in(user.id, user.tenant_id, False, why, role_scope(user))
            raise InvalidCredentialsException(why, 0)
        if self._accepted.was_used(str(user.id), code) or not await self._mfa.verify(user.id, code):
            await self._fail_code(user)
        role, landing = self._role_and_landing(user, return_to)
        self._accepted.remember(str(user.id), code)
        await self._failed.register_success(user)
        session = await self._issuer.issue_session(user.id, previous_session_id)
        await self._audit.record_sign_in(user.id, user.tenant_id, True, role_scope=role.name.lower())
        return {"user_id": user.id, "role": role, "redirect_to": landing, "session": session}

    async def _owner_of(self, step_one: object):
        owner = self._tokens.consume(step_one)
        try:
            user = await self._users.get_by_id(uuid.UUID(owner)) if owner else None
        except ValueError:
            user = None
        if user is None:
            raise UnauthorizedException("step one missing or used")
        return user

    async def _fail_code(self, user: object) -> None:
        left = (await self._failed.register_failure(user))["attempts_left"]
        await self._audit.record_sign_in(user.id, user.tenant_id, False, "wrong_code", role_scope(user))
        raise InvalidCodeException("wrong_code", left)

    def _role_and_landing(self, user: object, return_to: str | None) -> tuple[AdminRole, str]:
        try:
            role = AdminRole(int(user.role_code))
        except (TypeError, ValueError):
            raise ForbiddenException("role unknown") from None
        landing = self._paths.choose_redirect(role, return_to)
        if landing is None:
            raise ForbiddenException("role without a landing page")
        return role, landing
