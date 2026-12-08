"""
@file     libs/accounts/services/mfa_enrolment_service.py
@module   Session and credentials
@description
  Registers the authenticator app and signs the person in with the first code.
  In plain words: a secret is made and held in the flow, shown once; the first right code stores it sealed, ends the earlier app and opens the session.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/mfa_enrolment_service.py
@lld-synced v0.1
@status   built
@story    US-LGN01-009
@subtask  ST-LGN01-009-BE-03
@contract C-LGN01-08, C-LGN01-09
@owasp   A07 AC-SEC-LGN-01-05
"""
import uuid
from typing import Any

import pyotp

from libs.accounts.enums.admin_role_enum import AdminRole
from libs.accounts.errors.invalid_code_exception import InvalidCodeException
from libs.accounts.errors.link_invalid_exception import LinkInvalidException
from libs.accounts.policies.return_path_policy import ReturnPathPolicy
from libs.accounts.repositories.mfa_factor.contract import MfaFactorRepository
from libs.accounts.repositories.user.contract import UserRepository
from libs.accounts.services.auth_audit_service import AuthAuditService
from libs.accounts.services.failed_attempt_service import FailedAttemptService
from libs.accounts.services.flow_value_service import FlowValueService
from libs.accounts.services.mfa_secret_cipher_service import MfaSecretCipher
from libs.accounts.services.mfa_service import ISSUER, STEP_SECONDS, totp_step
from libs.accounts.services.session_issue_service import SessionIssueService
from libs.common import ClockService, ForbiddenException

APP_PURPOSES = ("mfa_reset", "both")  # the links that are not used up by the password step


class MfaEnrolmentService:
    """
    @class MfaEnrolmentService
    @story US-LGN01-009
    @subtask ST-LGN01-009-BE-03
    @contract C-LGN01-08, C-LGN01-09
    @owasp A07 AC-SEC-LGN-01-05
    In plain words: `start_setup` needs a live flow value in the app stage (an app reset, or after the password step) and gives the secret and the otpauth address; the secret is held in the cache
    only. `register` checks six digits against the held secret; a wrong code adds one to the failure counter; a right one stores the sealed secret (earlier app replaced), uses that time step,
    uses up an app-reset or combined-reset link, opens the session, ends the flow and is audited. Nothing here stores or returns the secret after the first answer.
    @dependencies FlowValueService, MfaSecretCipher, MfaFactorRepository, UserRepository, SessionIssueService, FailedAttemptService, AuthAuditService, ClockService
    Class RTM: US-LGN01-009 | ST-LGN01-009-BE-03 | C-LGN01-08, C-LGN01-09 | A07 AC-SEC-LGN-01-05
    """

    def __init__(self, flow: FlowValueService, cipher: MfaSecretCipher, factors: MfaFactorRepository, users: UserRepository,
                 sessions: SessionIssueService, failures: FailedAttemptService, audit: AuthAuditService, clock: ClockService, paths: ReturnPathPolicy, links: Any = None) -> None:
        self._flow, self._cipher, self._factors, self._users = flow, cipher, factors, users
        self._sessions, self._failures, self._audit, self._clock, self._paths = sessions, failures, audit, clock, paths
        self._links = links  # the link store: an app reset and a combined reset use their link up here, at the end

    async def start_setup(self, flow_value: object) -> dict:
        """
        @method MfaEnrolmentService.start_setup
        @story US-LGN01-009
        Makes a new secret (the secure random source of pyotp), holds it pending in the flow and answers once with the text and the otpauth address.
        Asking again replaces the held secret.
        """
        record, user = await self._stage(flow_value)
        seed = pyotp.random_base32()
        self._flow.hold_pending_secret(flow_value, seed)
        return {"secret": seed, "otpauth_uri": self.build_otpauth_uri(seed, user.username)}

    @staticmethod
    def build_otpauth_uri(secret: str, account_name: str) -> str:
        """
        @method MfaEnrolmentService.build_otpauth_uri
        @story US-LGN01-009
        The address an authenticator app reads: issuer FaceDetectAPI, the person's user name, 30-second steps, six digits.
        """
        return pyotp.TOTP(secret, interval=STEP_SECONDS).provisioning_uri(name=account_name, issuer_name=ISSUER)

    async def register(self, flow_value: object, code: object, previous_session_id: uuid.UUID | None = None) -> dict:
        """
        @method MfaEnrolmentService.register
        @story US-LGN01-009
        Returns {user_id, role, redirect_to, session} as the code step does; the session is the new access and refresh pair. A locked account is refused like a wrong code.
        """
        record, user = await self._stage(flow_value)
        if self._failures.is_locked(user):
            raise InvalidCodeException("locked", 0)
        secret = self._flow.pending_secret(flow_value)
        step = totp_step(secret, code, self._clock.now_utc()) if secret else None
        if step is None:
            state = await self._failures.register_failure(user)
            raise InvalidCodeException("registration code", state["attempts_left"])
        await self._factors.replace_factor(user.id, self._cipher.encrypt(secret, user.id))
        await self._factors.mark_used(user.id, step)
        await self._factors.confirm(user.id, self._clock.now_utc())
        if self._links is not None and record.get("purpose") in APP_PURPOSES:
            await self._links.mark_used(uuid.UUID(record["link"]), self._clock.now_utc())
        session = await self._sessions.issue_session(user.id, previous_session_id)
        self._flow.end(flow_value)
        await self._failures.register_success(user)
        await self._audit.record_registration(user.id, user.tenant_id)
        role = AdminRole(int(user.role_code))
        landing = self._paths.choose_redirect(role, None)
        if landing is None:
            raise ForbiddenException("role without a landing page")
        return {"user_id": user.id, "role": role, "redirect_to": landing, "session": session}

    async def _stage(self, flow_value: object) -> tuple[dict, Any]:
        record = self._flow.read(flow_value)
        if record is None or not (record.get("password_set") or record["purpose"] == "mfa_reset"):
            raise LinkInvalidException()
        user = await self._users.get(uuid.UUID(record["user"]))
        if user is None:
            raise LinkInvalidException()
        return record, user
