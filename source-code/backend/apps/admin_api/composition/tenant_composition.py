"""
@file     apps/admin_api/composition/tenant_composition.py
@module   Admin API
@description
  Joins the tenant services to their routes on a running app.
  In plain words: `TenantComposition(settings, factory, principal_of, clock)` builds the onboarding and invitation services over the platform session factory and gives the tenant router: create a tenant and resend the invitation.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-08
@contract C-PLT01-02
@owasp   A01 A05 AC-SEC-PLT-05-01
"""
from collections.abc import Awaitable, Callable
from typing import Any

from fastapi import APIRouter, Request

from apps.admin_api.composition.mail_composition import MailComposition
from apps.admin_api.dependencies.platform_role_dependency import PlatformRoleDependency
from apps.admin_api.routers.tenants.tenants_router import build_tenants_router
from apps.admin_api.utils.first_admin_adapter_util import FirstAdminAdapter
from config.security_settings import SecuritySettings
from libs.access import RolePermissionPolicy
from libs.accounts import (
    AdminSessionDatabaseRepository,
    AdminUserDatabaseRepository,
    InvitationLinkDatabaseRepository,
    InvitationLinkService,
    PasswordHashService,
)
from libs.audit import AuditAction, AuditChainService, SessionAuditWriter
from libs.common import ClockService, Principal, RequestLimitService, SecureTokenService
from libs.database import (
    IdempotencyGuard,
    IdempotencyKeyDatabaseRepository,
    IdempotencyService,
    PerCallRepositoryService,
    UnitOfWorkService,
)
from libs.employees import EmployeeErasureDatabaseRepository, EmployeeErasureService
from libs.tenants import (
    AllowanceDatabaseRepository,
    AllowanceWarningService,
    InvitationService,
    OnboardingService,
    TenantAllowanceService,
    TenantDatabaseRepository,
    TenantFeaturesDatabaseRepository,
    TenantFeaturesService,
    TenantLifecycleService,
    TenantLimitsDatabaseRepository,
    TenantListService,
    TenantPurgeDatabaseRepository,
    TenantPurgeService,
)


class TenantComposition:
    """
    @class TenantComposition
    @story US-PLT01-002
    @subtask ST-PLT01-002-BE-08
    @contract C-PLT01-02
    @owasp A01 A05 AC-SEC-PLT-05-01
    In plain words: every service is built here from what it is given; the roles check runs before the body is read; the first administrator is made
    in the same unit of work as the tenant; the audit entry names the tenant and holds no address and no link.
    @dependencies OnboardingService, InvitationService, FirstAdminAdapter, IdempotencyGuard, PlatformRoleDependency
    Class RTM: US-PLT01-002 | ST-PLT01-002-BE-08 | C-PLT01-02 | A01 A05 AC-SEC-PLT-05-01
    """

    def __init__(self, settings: SecuritySettings, factory: Callable[[], Any], principal_of: Callable[[Request], Awaitable[Principal]],
                 clock: ClockService | None = None, mail: MailComposition | None = None) -> None:
        self._settings, self._factory, self._principal_of = settings, factory, principal_of
        self._clock, self._mail = clock or ClockService(), mail or MailComposition(settings)

    def purge_job(self) -> Any:
        """The hourly job that deletes the records of an offboarded tenant after its keep period; None unless TENANT_PURGE_ENABLED is on."""
        if not self._settings.tenant_purge_enabled:
            return None
        writer = SessionAuditWriter(self._factory, AuditChainService(self._settings), self._clock)
        return TenantPurgeService(PerCallRepositoryService(self._factory, TenantPurgeDatabaseRepository), writer, self._clock)

    def allowance_job(self) -> Any:
        """The hourly allowance job (the 80 per cent warning), to run beside the API."""
        writer = SessionAuditWriter(self._factory, AuditChainService(self._settings), self._clock)

        async def audit(actor: str, target: str, tenant_id: Any, details: dict[str, Any]) -> None:
            await writer.record(actor, AuditAction.ADMIN_ACTION, target, "success", tenant_id=tenant_id, details=details)

        return AllowanceWarningService(UnitOfWorkService(self._factory), AllowanceDatabaseRepository, audit, self._clock)

    def routers(self) -> list[APIRouter]:
        """The tenant router to attach to the app."""
        clock, hasher, tokens = self._clock, PasswordHashService(self._settings), SecureTokenService()
        audit_writer = SessionAuditWriter(self._factory, AuditChainService(self._settings), clock)
        unit = UnitOfWorkService(self._factory)

        def admins_for(session: Any) -> FirstAdminAdapter:
            links = InvitationLinkService(InvitationLinkDatabaseRepository(session), tokens, clock)
            return FirstAdminAdapter(AdminUserDatabaseRepository(session), links, hasher, tokens)

        async def audit(actor: str, target: str, tenant_id: Any, details: dict[str, Any]) -> None:
            await audit_writer.record(actor, AuditAction.ADMIN_ACTION, target, "success", tenant_id=tenant_id, details={"event": "tenant_created", **details})

        async def features_audit(actor: str, target: str, tenant_id: Any, details: dict[str, Any]) -> None:
            await audit_writer.record(actor, AuditAction.ADMIN_ACTION, target, "success", tenant_id=tenant_id, details=details)

        invitations = InvitationService(unit, admins_for, self._mail.invitation_sender, features_audit)
        onboarding = OnboardingService(unit, TenantDatabaseRepository, TenantLimitsDatabaseRepository, admins_for, invitations, audit, clock)
        guard = IdempotencyGuard(IdempotencyService(PerCallRepositoryService(self._factory, IdempotencyKeyDatabaseRepository), clock))
        listing = TenantListService(unit, TenantDatabaseRepository)
        
        async def end_sessions(session: Any, tenant_id: Any) -> int:
            return await AdminSessionDatabaseRepository(session).end_all_for_tenant(tenant_id, clock.now_utc())

        erasure = EmployeeErasureService(unit, EmployeeErasureDatabaseRepository, audit_writer)

        lifecycle = TenantLifecycleService(unit, TenantDatabaseRepository, TenantLimitsDatabaseRepository, audit, end_sessions=end_sessions, erase_faces=erasure.erase_tenant_faces)
        features = TenantFeaturesService(unit, TenantDatabaseRepository, TenantFeaturesDatabaseRepository, features_audit)
        allowance = TenantAllowanceService(unit, TenantDatabaseRepository, TenantLimitsDatabaseRepository, AllowanceDatabaseRepository, clock)
        return [build_tenants_router(onboarding, invitations, PlatformRoleDependency(RolePermissionPolicy()), self._principal_of, guard, listing=listing, limits=RequestLimitService(self._settings), lifecycle=lifecycle, features=features, allowance=allowance, console_base_url=self._settings.console_base_url)]
