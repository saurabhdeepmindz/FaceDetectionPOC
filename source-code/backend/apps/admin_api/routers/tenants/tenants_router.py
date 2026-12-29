"""
@file     apps/admin_api/routers/tenants/tenants_router.py
@module   Tenant administration
@description
  Tenant routes: create and resend the invitation.
  In plain words: thin routes: the guard, the schema, one service call; no rule lives here.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/apps/admin_api/routers/tenants/tenants_router.py
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-01
@contract C-PLT01-02, C-PLT01-06
"""
import uuid
from collections.abc import Awaitable, Callable

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse

from apps.admin_api.dependencies.platform_role_dependency import PlatformRoleDependency
from apps.admin_api.presenters.tenants.tenant_presenter import TenantPresenter
from apps.admin_api.schemas.tenants.create_tenant_schema import CreateTenantSchema
from apps.admin_api.schemas.tenants.features_change_schema import FeaturesChangeSchema
from apps.admin_api.schemas.tenants.tenant_change_schema import (
    DeleteTenantSchema,
    KeepPeriodSchema,
    LimitsChangeSchema,
    StatusChangeSchema,
)
from libs.common import InvalidRequestException, Principal, RequestLimitService, TenantScope
from libs.database import IdempotencyGuard
from libs.tenants import (
    InvitationService,
    NewTenant,
    OnboardingService,
    TenantAllowanceService,
    TenantFeaturesService,
    TenantLifecycleService,
    TenantListService,
)

PREFIX = "/admin/v1/tenants"
KEY_HEADER = "Idempotency-Key"


def build_tenants_router(onboarding: OnboardingService, invitations: InvitationService, roles: PlatformRoleDependency,
                         principal_of: Callable[[Request], Awaitable[Principal]], guard: IdempotencyGuard,
                         presenter: TenantPresenter | None = None, listing: TenantListService | None = None, limits: RequestLimitService | None = None,
                         lifecycle: TenantLifecycleService | None = None, features: TenantFeaturesService | None = None,
                         allowance: TenantAllowanceService | None = None, console_base_url: str | None = None) -> APIRouter:
    """
    @class tenants_router
    @story US-PLT01-002, US-PLT01-003
    @subtask ST-PLT01-002-BE-01, ST-PLT01-003-BE-02
    @contract C-PLT01-02, C-PLT01-06
    @owasp A01 AC-SEC-PLT-05-01
    In plain words: builds the routes from the services it is given. `GET` lists tenants for both platform roles (q, status, offset, limit). Both routes first ask the guard (Super Administrator only, checked before the body is read),
    then make one service call. Create needs an Idempotency-Key: the same key and body twice gives the first answer and one tenant.
    @dependencies OnboardingService, InvitationService, PlatformRoleDependency, IdempotencyGuard, TenantPresenter
    Class RTM: US-PLT01-002, US-PLT01-003 | ST-PLT01-002-BE-01, ST-PLT01-003-BE-02 | C-PLT01-02, C-PLT01-06 | A01 AC-SEC-PLT-05-01
    """
    view = presenter or TenantPresenter()
    router = APIRouter(prefix=PREFIX, tags=["tenants"])

    async def super_admin(request: Request) -> Principal:
        return roles.require_super_admin(await principal_of(request))

    super_admin.is_access_guard = True  # type: ignore[attr-defined]  # the route inventory reads this mark

    async def platform_reader(request: Request) -> Principal:
        return roles.require_platform_read(await principal_of(request))

    platform_reader.is_access_guard = True  # type: ignore[attr-defined]  # the route inventory reads this mark

    if listing is not None:
        @router.get("")
        async def list_tenants(q: str | None = None, status: str | None = None, offset: int = 0, limit: int | None = None,
                               principal: Principal = Depends(platform_reader)) -> JSONResponse:  # noqa: B008
            """@method tenants_router.list_tenants  200 `{items, total, offset, limit}`; both platform roles may read; a bad filter is 400."""
            size = (limits or RequestLimitService()).cap_page_size(limit, 25)
            rows, total = await listing.list(TenantScope.platform_wide(principal.subject_id), q, status, offset, size)
            return JSONResponse({"items": [view.present_list_item(row) for row in rows], "total": total, "offset": offset, "limit": size}, headers={"Cache-Control": "no-store"})

    if lifecycle is not None:
        @router.get("/{tenant_id}")
        async def tenant_detail(tenant_id: uuid.UUID, principal: Principal = Depends(platform_reader)) -> JSONResponse:  # noqa: B008
            """@method tenants_router.tenant_detail  200 the tenant with its limits; 404 unknown; both platform roles may read."""
            tenant, found = await lifecycle.detail(TenantScope.platform_wide(principal.subject_id), tenant_id)
            return JSONResponse(view.present_detail(tenant, found), headers={"Cache-Control": "no-store"})

        @router.post("/{tenant_id}/status")
        async def change_status(tenant_id: uuid.UUID, body: StatusChangeSchema, principal: Principal = Depends(super_admin)) -> JSONResponse:  # noqa: B008
            """@method tenants_router.change_status  200 the tenant as it is now; 409 a step that is not allowed; 400 a wrong target or confirmation; Super Administrator only."""
            scope = TenantScope.platform_wide(principal.subject_id)
            await lifecycle.change_status(scope, str(principal.subject_id), tenant_id, body.status, body.confirm, body.reason)
            tenant, found = await lifecycle.detail(scope, tenant_id)
            return JSONResponse(view.present_detail(tenant, found), headers={"Cache-Control": "no-store"})

        @router.put("/{tenant_id}/limits")
        async def change_limits(tenant_id: uuid.UUID, body: LimitsChangeSchema, principal: Principal = Depends(super_admin)) -> JSONResponse:  # noqa: B008
            """@method tenants_router.change_limits  200 the two limits; 400 out of range; 409 for an offboarded tenant; Super Administrator only."""
            set_to = await lifecycle.set_limits(TenantScope.platform_wide(principal.subject_id), str(principal.subject_id), tenant_id, body.requests_per_minute, body.monthly_allowance)
            return JSONResponse(set_to, headers={"Cache-Control": "no-store"})

        @router.put("/{tenant_id}/keep-period")
        async def change_keep_period(tenant_id: uuid.UUID, body: KeepPeriodSchema, principal: Principal = Depends(super_admin)) -> JSONResponse:  # noqa: B008
            """@method tenants_router.change_keep_period  200 `{keep_months}`; 400 outside 1 to 120; 404 unknown; Super Administrator only. For an offboarded tenant the keep date moves with it."""
            months = await lifecycle.set_keep_months(TenantScope.platform_wide(principal.subject_id), str(principal.subject_id), tenant_id, body.keep_months)
            return JSONResponse({"keep_months": months}, headers={"Cache-Control": "no-store"})

        @router.post("/{tenant_id}/delete")
        async def delete_tenant(tenant_id: uuid.UUID, body: DeleteTenantSchema, principal: Principal = Depends(super_admin)) -> JSONResponse:  # noqa: B008
            """@method tenants_router.delete_tenant  200 `{deleted, rows_deleted}`; 400 wrong short code; 404 unknown; Super Administrator only."""
            removed = await lifecycle.delete_tenant(TenantScope.platform_wide(principal.subject_id), str(principal.subject_id), tenant_id, body.confirm, body.reason)
            return JSONResponse({"deleted": True, "rows_deleted": removed}, headers={"Cache-Control": "no-store"})

    if features is not None:
        @router.get("/{tenant_id}/features")
        async def tenant_features(tenant_id: uuid.UUID, principal: Principal = Depends(platform_reader)) -> JSONResponse:  # noqa: B008
            """@method tenants_router.tenant_features  200 `{features: {name: true|false}}`; 404 unknown; both platform roles may read."""
            found = await features.read(TenantScope.platform_wide(principal.subject_id), tenant_id)
            return JSONResponse({"features": found}, headers={"Cache-Control": "no-store"})

        @router.put("/{tenant_id}/features")
        async def change_features(tenant_id: uuid.UUID, body: FeaturesChangeSchema, principal: Principal = Depends(super_admin)) -> JSONResponse:  # noqa: B008
            """@method tenants_router.change_features  200 every capability as it is now; 400 a name that is not a capability; 409 offboarded; Super Administrator only."""
            done = await features.change(TenantScope.platform_wide(principal.subject_id), str(principal.subject_id), tenant_id, body.features)
            return JSONResponse({"features": done}, headers={"Cache-Control": "no-store"})

    if allowance is not None:
        @router.get("/{tenant_id}/allowance")
        async def tenant_allowance(tenant_id: uuid.UUID, principal: Principal = Depends(platform_reader)) -> JSONResponse:  # noqa: B008
            """@method tenants_router.tenant_allowance  200 the month, the allowance, the checks used, the whole per cent and whether the 80 per cent warning was raised; 404 unknown."""
            return JSONResponse(await allowance.view(TenantScope.platform_wide(principal.subject_id), tenant_id), headers={"Cache-Control": "no-store"})

    @router.post("", status_code=201)
    async def create_tenant(body: CreateTenantSchema, request: Request, principal: Principal = Depends(super_admin)) -> JSONResponse:  # noqa: B008
        """@method tenants_router.create_tenant  201 with the tenant, its limits and the first administrator (address masked)."""
        key = request.headers.get(KEY_HEADER)
        if key is None:
            raise InvalidRequestException([(KEY_HEADER, "required")])
        scope = TenantScope.platform_wide(principal.subject_id)

        async def act() -> dict:
            made = await onboarding.create_tenant(scope, NewTenant(**body.model_dump()))
            return view.present_created(made.tenant, made.limits, made.first_admin, made.invitation_sent)

        payload, _ = await guard.run_once(scope, key, body.model_dump(mode="json"), act)
        return JSONResponse(payload, status_code=201)

    @router.post("/{tenant_id}/invitation/resend")
    async def resend_invitation(tenant_id: uuid.UUID, principal: Principal = Depends(super_admin)) -> JSONResponse:  # noqa: B008
        """@method tenants_router.resend_invitation  200 {invitation_sent}; 409 ALREADY_ACCEPTED after the password was set."""
        sent = await invitations.resend(TenantScope.platform_wide(principal.subject_id), tenant_id)
        return JSONResponse({"invitation_sent": sent})

    if console_base_url:
        @router.post("/{tenant_id}/invitation/link")
        async def invitation_link(tenant_id: uuid.UUID, principal: Principal = Depends(super_admin)) -> JSONResponse:  # noqa: B008
            """@method tenants_router.invitation_link  200 {link, valid_days} once, a fresh one-time link to hand over by another route; 409 ALREADY_ACCEPTED; 404 no first administrator. Super Administrator only."""
            raw = await invitations.new_link(TenantScope.platform_wide(principal.subject_id), str(principal.subject_id), tenant_id)
            return JSONResponse({"link": f"{console_base_url.rstrip('/')}/set-password?token={raw}", "valid_days": 7}, headers={"Cache-Control": "no-store"})

    return router
