"""
@file     libs/tenants/services/onboarding_service.py
@module   Tenant administration
@description
  OnboardingService.
  In plain words: creates a tenant with its limits and first administrator in one unit of work, then sends the invitation and writes the audit entry.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/libs/tenants/services/onboarding_service.py
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-03
@contract C-PLT01-02
"""
import logging
import uuid
from collections.abc import Awaitable, Callable
from typing import Any

from libs.common import ClockService, ConflictException, TenantScope
from libs.database import UnitOfWorkService
from libs.tenants.enums.tenant_status_enum import TenantStatus
from libs.tenants.errors.short_code_in_use_exception import ShortCodeInUseException
from libs.tenants.models.new_tenant_model import NewTenant, OnboardingResult
from libs.tenants.models.tenant_limits_model import TenantLimitsModel
from libs.tenants.models.tenant_model import TenantModel
from libs.tenants.ports.first_admin_port import FirstAdminPort
from libs.tenants.repositories.tenant.contract import TenantRepository
from libs.tenants.repositories.tenant_limits.contract import TenantLimitsRepository
from libs.tenants.services.invitation_service import InvitationService

AuditWriter = Callable[[str, str, uuid.UUID, dict[str, Any]], Awaitable[None]]
log = logging.getLogger(__name__)


class OnboardingService:
    """
    @class OnboardingService
    @story US-PLT01-002
    @subtask ST-PLT01-002-BE-03
    @contract C-PLT01-02
    @owasp A04 AC-SEC-PLT-05-05
    @owasp A09 AC-SEC-PLT-05-10
    In plain words: one unit of work saves the tenant (active), its limits and the invited first administrator; any failure leaves nothing behind.
    The short code is checked first (any letter case, offboarded tenants included) and the unique index closes the race of two calls at once.
    After the commit the invitation is sent (a mail failure does not undo the tenant: `invitation_sent` is false), then one audit entry is written.
    @dependencies UnitOfWorkService, TenantRepository, TenantLimitsRepository, FirstAdminPort, InvitationService
    Class RTM: US-PLT01-002 | ST-PLT01-002-BE-03 | C-PLT01-02 | A04 AC-SEC-PLT-05-05; A09 AC-SEC-PLT-05-10
    """

    def __init__(self, unit_of_work: UnitOfWorkService, tenants_for: Callable[[Any], TenantRepository],
                 limits_for: Callable[[Any], TenantLimitsRepository], admins_for: Callable[[Any], FirstAdminPort],
                 invitations: InvitationService, audit: AuditWriter, clock: ClockService | None = None) -> None:
        self._uow, self._tenants_for, self._limits_for, self._admins_for = unit_of_work, tenants_for, limits_for, admins_for
        self._invitations, self._audit, self._clock = invitations, audit, clock or ClockService()

    async def create_tenant(self, scope: TenantScope, command: NewTenant) -> OnboardingResult:
        async def save(session: Any) -> tuple[TenantModel, uuid.UUID]:
            return await self._save(session, command)

        tenant, user_id = (await self._uow.run(scope, [save]))[0]
        sent = await self._invitations.send_first_admin_invitation(scope, user_id, command.admin_email)
        result = OnboardingResult(
            tenant, {"requests_per_minute": command.requests_per_minute, "monthly_allowance": command.monthly_allowance},
            {"name": command.admin_name, "email": command.admin_email}, sent)
        await self.write_creation_audit(scope, result, command)
        return result

    async def write_creation_audit(self, scope: TenantScope, result: OnboardingResult, command: NewTenant) -> None:
        """One entry: who, which tenant, delivery type, starting limits and the invitation result (no address, no link)."""
        details = {"delivery_type": command.delivery_type.value, **result.limits, "invitation_sent": result.invitation_sent}
        try:
            await self._audit(scope.actor_id, f"tenant:{result.tenant.id}", result.tenant.id, details)
        except Exception:  # noqa: BLE001
            log.error("the audit entry of a tenant creation could not be written")

    async def _save(self, session: Any, command: NewTenant) -> tuple[TenantModel, uuid.UUID]:
        tenants = self._tenants_for(session)
        other = await tenants.get_by_short_code_ci(command.short_code)
        if other is not None:
            raise ShortCodeInUseException(other.name)
        tenant = TenantModel(
            name=command.name, short_code=command.short_code.strip(), status=TenantStatus.ACTIVE.value, delivery_type=command.delivery_type.value,
            region=command.region, primary_contact=command.primary_contact, created_at=self._clock.now_utc())
        try:
            tenant = await tenants.insert(tenant)
        except ConflictException as clash:
            raise ShortCodeInUseException() from clash
        await self._limits_for(session).create(
            TenantLimitsModel(tenant_id=tenant.id, requests_per_minute=command.requests_per_minute, monthly_allowance=command.monthly_allowance))
        user_id = await self._admins_for(session).create_first_admin(tenant.id, command.admin_name, command.admin_email)
        return tenant, user_id
