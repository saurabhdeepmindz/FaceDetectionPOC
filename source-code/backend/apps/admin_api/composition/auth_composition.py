"""
@file     apps/admin_api/composition/auth_composition.py
@module   Admin API
@description
  Joins the sign-in and credential services to their routes on a running app.
  In plain words: `AuthComposition(settings, factory)` builds every service from the settings, the platform session factory and the cache, and gives the login, code, link-check, set-password, app-registration and `me` routers; nothing is read from a global.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-14
@contract C-LGN01-01, C-LGN01-02, C-LGN01-06, C-LGN01-07
@owasp   A05 AC-SEC-PLT-29
"""
from collections.abc import Callable
from typing import Any

from fastapi import APIRouter, Request

from apps.admin_api.composition.mail_composition import MailComposition
from apps.admin_api.presenters.session_cookie_presenter import SessionCookiePresenter
from apps.admin_api.routers.auth.auth_router import build_auth_router
from apps.admin_api.routers.auth.credential_links_router import build_credential_links_router
from apps.admin_api.routers.auth.me_router import build_me_router
from apps.admin_api.routers.auth.reset_requests_router import build_reset_requests_router
from apps.admin_api.routers.auth.session_router import build_session_router
from apps.admin_api.routers.users import build_platform_audit_router, build_users_router
from apps.admin_api.utils.auth_cookie_util import AuthCookieUtil
from config.console_routes import ConsoleRoutes
from config.security_settings import SecuritySettings
from libs.access import SessionAuthenticationService
from libs.accounts import (
    AcceptedCodeService,
    AccountInvitationService,
    AccountInviteService,
    AccountMfaResetService,
    AccountRemoveService,
    AccountRoleService,
    AccountStatusService,
    AccountUnlockService,
    AdminSessionDatabaseRepository,
    AdminUserDatabaseRepository,
    ApproverRulePolicy,
    AuthAuditService,
    AuthSettingsDatabaseRepository,
    AuthSettingsService,
    CodeStepService,
    FailedAttemptService,
    FlowValueService,
    InvitationLinkDatabaseRepository,
    InvitationLinkService,
    LinkCheckService,
    LoginFlowService,
    MfaEnrolmentService,
    MfaFactorDatabaseRepository,
    MfaSecretCipher,
    MfaService,
    PasswordHashService,
    PasswordHistoryDatabaseRepository,
    PasswordPolicy,
    PasswordService,
    ResetApprovalService,
    ResetListService,
    ResetRequestDatabaseRepository,
    ResetRequestService,
    ReturnPathPolicy,
    SessionCookieService,
    SessionDatabaseRepository,
    SessionIssueService,
    SessionLifecycleService,
    SessionService,
    SessionTimePolicy,
    SetPasswordService,
    StepOneTokenService,
    UserDatabaseRepository,
    UserListService,
)
from libs.audit import (
    AuditChainService,
    PlatformAuditReadDatabaseRepository,
    PlatformAuditReadService,
    SessionAuditWriter,
)
from libs.cache import InMemoryCacheStore, RateLimitService
from libs.common import ClockService, SecretCipherService, SecureTokenService
from libs.database import (
    IdempotencyGuard,
    IdempotencyKeyDatabaseRepository,
    IdempotencyService,
    PerCallRepositoryService,
    UnitOfWorkService,
)
from libs.tenants import DatabaseTenantStatus

ACCESS_COOKIE = SessionCookieService().attributes("access")["name"]


class AuthComposition:
    """
    @class AuthComposition
    @story US-LGN01-001
    @subtask ST-LGN01-001-BE-14
    @contract C-LGN01-01, C-LGN01-02, C-LGN01-06, C-LGN01-07
    @owasp A05 AC-SEC-PLT-29
    In plain words: `routers()` gives the routers of the sign-in and credential routes with real services behind them. Single calls go through a repository that opens its own session;
    set-password runs in one unit of work. The factory must connect as the platform role: these services run before anyone is signed in, and the app role may not switch to it. The cache is in memory
    (one process) unless one is handed in.
    @dependencies SecuritySettings, a session factory, a cache store
    Class RTM: US-LGN01-001 | ST-LGN01-001-BE-14 | C-LGN01-01, C-LGN01-02, C-LGN01-06, C-LGN01-07 | A05 AC-SEC-PLT-29
    """

    def __init__(self, settings: SecuritySettings, factory: Callable[[], Any], cache: Any = None, clock: ClockService | None = None, mail: Any = None) -> None:
        if settings.secret_cipher_key is None or settings.audit_hmac_key is None:
            raise ValueError("the cipher key and the audit key are needed")
        self._settings, self._factory, self._mail = settings, factory, mail or MailComposition(settings)
        self._cache, self._clock = cache if cache is not None else InMemoryCacheStore(), clock or ClockService()
        self._build()

    def _repo(self, repository: type) -> PerCallRepositoryService:
        return PerCallRepositoryService(self._factory, repository)

    @property
    def cache(self) -> Any:
        """The cache store this composition uses (the key router shares it, so a revoked key leaves the same cache)."""
        return self._cache

    def _build(self) -> None:
        s, clock, cache = self._settings, self._clock, self._cache
        admin_users, users = self._repo(AdminUserDatabaseRepository), self._repo(UserDatabaseRepository)
        links, factors = self._repo(InvitationLinkDatabaseRepository), self._repo(MfaFactorDatabaseRepository)
        hasher, tokens, limiter = PasswordHashService(s), SecureTokenService(), RateLimitService(cache)
        audit = AuthAuditService(SessionAuditWriter(self._factory, AuditChainService(s), clock))
        limits = AuthSettingsService(self._repo(AuthSettingsDatabaseRepository), audit)
        failed = FailedAttemptService(admin_users, limits, audit, clock, self._mail.locked_notice_sender)
        sessions = SessionService(self._repo(SessionDatabaseRepository), tokens, SessionTimePolicy(), clock)
        issuer = SessionIssueService(sessions)
        paths = ReturnPathPolicy(ConsoleRoutes.landing_for, ConsoleRoutes.pages_for)
        mfa = MfaService(factors, SecretCipherService(s), clock)
        step_one = StepOneTokenService(cache)
        flow, link_service = FlowValueService(cache, tokens), InvitationLinkService(links, tokens, clock)
        cookies = AuthCookieUtil(SessionCookiePresenter(SessionCookieService()))

        async def person_ok(user_id: Any) -> bool:
            return await users.get(user_id) is not None

        def passwords_on(session: Any) -> PasswordService:
            return PasswordService(UserDatabaseRepository(session), PasswordHistoryDatabaseRepository(session), link_service, PasswordPolicy(hasher), hasher, clock, self._mail.reset_deliver)

        def bound(session: Any) -> tuple[Any, Any, Any]:
            return UserDatabaseRepository(session), InvitationLinkDatabaseRepository(session), passwords_on(session)

        setter = SetPasswordService(flow, None, None, None, audit, clock, UnitOfWorkService(self._factory), bound)
        enrol = MfaEnrolmentService(flow, MfaSecretCipher(SecretCipherService(s)), factors, users, issuer, failed, audit, clock, paths, links)
        tenant_status = DatabaseTenantStatus(self._factory)

        async def tenant_open(tenant_id: str) -> bool:
            state = await tenant_status.describe(tenant_id)
            return state is not None and state.status == "active"

        login = LoginFlowService(admin_users, hasher, step_one, failed, audit, limits, limiter, cache, tenant_open)
        code = CodeStepService(step_one, admin_users, mfa, AcceptedCodeService(cache), failed, issuer, paths, audit, limiter, tenant_open)
        check = LinkCheckService(links, person_ok, flow, limiter, clock)
        session_auth = SessionAuthenticationService(sessions, users, tenant_open)

        async def principal_of(request: Request) -> Any:
            return await session_auth.authenticate(request.cookies.get(ACCESS_COOKIE))

        lifecycle = SessionLifecycleService(sessions, admin_users, limits, audit, clock)

        async def tenant_of(user_id: Any) -> Any:
            person = await users.get(user_id)
            return getattr(person, "tenant_id", None)

        def request_stores(session: Any) -> tuple[Any, Any]:
            return ResetRequestDatabaseRepository(session), UserDatabaseRepository(session)

        def approval_stores(session: Any) -> tuple[Any, Any, Any]:
            return ResetRequestDatabaseRepository(session), UserDatabaseRepository(session), InvitationLinkService(InvitationLinkDatabaseRepository(session), tokens, clock)

        unit = UnitOfWorkService(self._factory)
        asks = ResetRequestService(unit, request_stores, limiter, audit, clock)
        approvals = ResetApprovalService(unit, approval_stores, ApproverRulePolicy(), self._mail.approved_reset_sender, audit, clock)
        listing = ResetListService(unit, request_stores, ApproverRulePolicy(), clock)
        unlocker = AccountUnlockService(unit, request_stores, ApproverRulePolicy(), audit)
        users_listing = UserListService(unit, UserDatabaseRepository, ApproverRulePolicy())

        def status_stores(session: Any) -> tuple[Any, Any]:
            return UserDatabaseRepository(session), AdminSessionDatabaseRepository(session)

        statuses = AccountStatusService(unit, status_stores, ApproverRulePolicy(), audit, clock)
        roles = AccountRoleService(unit, status_stores, ApproverRulePolicy(), audit, clock)

        def invite_stores(session: Any) -> tuple[Any, Any]:
            return AdminUserDatabaseRepository(session), InvitationLinkService(InvitationLinkDatabaseRepository(session), tokens, clock)

        invitations = AccountInvitationService(unit, lambda session: (UserDatabaseRepository(session), InvitationLinkService(InvitationLinkDatabaseRepository(session), tokens, clock)), ApproverRulePolicy(), self._mail.invitation_sender, audit)
        inviter = AccountInviteService(unit, invite_stores, self._mail.invitation_sender, lambda: hasher.hash(tokens.new_token(32)), audit)
        remover = AccountRemoveService(unit, status_stores, ApproverRulePolicy(), audit, clock)
        factor_reset = AccountMfaResetService(unit, lambda session: (UserDatabaseRepository(session), AdminSessionDatabaseRepository(session), InvitationLinkService(InvitationLinkDatabaseRepository(session), tokens, clock)),
                                              ApproverRulePolicy(), self._mail.approved_reset_sender, audit, clock)
        platform_log = PlatformAuditReadService(unit, PlatformAuditReadDatabaseRepository, clock)
        once = IdempotencyGuard(IdempotencyService(self._repo(IdempotencyKeyDatabaseRepository), clock))

        self.principal_of = principal_of
        self._routers = [
            build_auth_router(login, code, cookies),
            build_credential_links_router(check, SessionCookiePresenter(SessionCookieService()), setter, enrol, cookies),
            build_session_router(lifecycle, sessions, cookies, lambda kind: SessionCookieService().attributes(kind)["name"], tenant_of),
            build_me_router(principal_of),
            build_reset_requests_router(asks, approvals, principal_of, once, listing, unlocker),
            build_users_router(users_listing, unlocker, principal_of, statuses, inviter, roles, invitations, remover, factor_reset),
            build_platform_audit_router(platform_log, principal_of),
        ]

    def routers(self) -> list[APIRouter]:
        """The routers to attach to the app, in order."""
        return list(self._routers)
