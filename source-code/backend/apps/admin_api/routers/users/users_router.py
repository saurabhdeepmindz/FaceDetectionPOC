"""
@file     apps/admin_api/routers/users/users_router.py
@module   Admin API
@description
  The account list and the unlock from it.
  In plain words: `GET /admin/v1/users` lists the accounts the signed-in person may manage; `POST /admin/v1/users/{user_id}/unlock` unlocks one of them. Rule L-D3 is checked on the server; nothing is cached by a browser.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-003
@subtask  ST-LGN01-003-BE-11
@contract C-LGN01-03
@owasp   A01 AC-SEC-LGN-01-03
"""
import uuid
from collections.abc import Awaitable, Callable

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse, Response

from apps.admin_api.schemas.users.user_change_schema import InviteSchema, RoleChangeSchema
from apps.admin_api.utils.no_store_response_util import NoStoreResponseUtil
from libs.accounts import (
    AccountInvitationService,
    AccountInviteService,
    AccountMfaResetService,
    AccountRemoveService,
    AccountRoleService,
    AccountStatusService,
    AccountUnlockService,
    UserListService,
)
from libs.common import Principal

PREFIX = "/admin/v1/users"


def build_users_router(listing: UserListService, unlocker: AccountUnlockService, principal_of: Callable[[Request], Awaitable[Principal]],
                       status: AccountStatusService | None = None, inviter: AccountInviteService | None = None,
                       roles: AccountRoleService | None = None, invitations: AccountInvitationService | None = None,
                       remover: AccountRemoveService | None = None, factor: AccountMfaResetService | None = None) -> APIRouter:
    """
    @class users_router
    @story US-LGN01-003
    @subtask ST-LGN01-003-BE-11
    @contract C-LGN01-03
    @owasp A01 AC-SEC-LGN-01-03
    In plain words: a signed-in person is needed for both routes; the list is empty for anyone who may manage nobody; an unlock, disable or enable of anyone but a named account is 403 (audited) or 404.
    @dependencies UserListService, AccountUnlockService
    Class RTM: US-LGN01-003 | ST-LGN01-003-BE-11 | C-LGN01-03 | A01 AC-SEC-LGN-01-03
    """
    router = APIRouter(prefix=PREFIX, tags=["users"])

    async def signed_in(request: Request) -> Principal:
        return await principal_of(request)

    signed_in.is_access_guard = True  # type: ignore[attr-defined]  # the route inventory reads this mark

    @router.get("")
    async def list_users(who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method users_router.list_users  200 `{items: [...], read_only}`: the accounts this person may manage (rule L-D3); View-only Support gets every platform account and tenant Administrator with `read_only: true`."""
        return NoStoreResponseUtil.apply(JSONResponse({"items": await listing.list_for(who), "read_only": listing.read_only(who)}))

    @router.post("/{user_id}/unlock")
    async def unlock_user(user_id: uuid.UUID, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method users_router.unlock_user  200 `{unlocked: true}`; 403 not the named approver (audited); 404 unknown account. Repeating it changes nothing."""
        return NoStoreResponseUtil.apply(JSONResponse(await unlocker.unlock_user(who, user_id)))

    if status is not None:
        @router.post("/{user_id}/disable")
        async def disable_user(user_id: uuid.UUID, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
            """@method users_router.disable_user  200 `{status: "disabled"}`; the person's console sessions end; 403 not the named approver (audited); 404 unknown account."""
            return NoStoreResponseUtil.apply(JSONResponse(await status.disable(who, user_id)))

        @router.post("/{user_id}/enable")
        async def enable_user(user_id: uuid.UUID, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
            """@method users_router.enable_user  200 `{status: "active"}` (or "invited"); 403 not the named approver (audited); 404 unknown account."""
            return NoStoreResponseUtil.apply(JSONResponse(await status.enable(who, user_id)))

    if inviter is not None:
        @router.post("", status_code=201)
        async def invite_user(body: InviteSchema, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
            """@method users_router.invite_user  201 `{id, username, role, status: "invited"}`; 403 a role the caller may not invite (audited); 409 address in use; 503 mail not sent and nothing kept."""
            return NoStoreResponseUtil.apply(JSONResponse(await inviter.invite(who, body.username, body.role), status_code=201))

    if roles is not None:
        @router.post("/{user_id}/role")
        async def change_role(user_id: uuid.UUID, body: RoleChangeSchema, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
            """@method users_router.change_role  200 `{role}`; the person's sessions end; 403 not the named approver, a role of the other side or an unknown role (audited); 404 unknown account."""
            return NoStoreResponseUtil.apply(JSONResponse(await roles.change(who, user_id, body.role)))

    if invitations is not None:
        @router.post("/{user_id}/invitation/resend")
        async def resend_invitation(user_id: uuid.UUID, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
            """@method users_router.resend_invitation  200 `{sent: true}`: a new link, the old one stops; 403 (audited); 404; 409 the person has signed in; 503 mail not sent."""
            return NoStoreResponseUtil.apply(JSONResponse(await invitations.resend(who, user_id)))

        @router.post("/{user_id}/invitation/cancel")
        async def cancel_invitation(user_id: uuid.UUID, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
            """@method users_router.cancel_invitation  200 `{cancelled: true}`: the unused account is removed; 403 (audited); 404; 409 signed in already or a tenant Administrator."""
            return NoStoreResponseUtil.apply(JSONResponse(await invitations.cancel(who, user_id)))

    if remover is not None:
        @router.delete("/{user_id}", status_code=204)
        async def remove_user(user_id: uuid.UUID, who: Principal = Depends(signed_in)) -> Response:  # noqa: B008
            """@method users_router.remove_user  204: the platform account is removed (kept for the audit trail) and its sessions end; 403 not the named approver, oneself or a tenant account (audited); 404 unknown; 409 LAST_SUPER_ADMIN."""
            await remover.remove(who, user_id)
            return NoStoreResponseUtil.apply(Response(status_code=204))

    if factor is not None:
        @router.post("/{user_id}/reset-mfa")
        async def reset_second_factor(user_id: uuid.UUID, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
            """@method users_router.reset_second_factor  200 `{sent: true}`: the person's sessions end and a link to register a new second factor is mailed; 403 (audited); 404; 409 nothing to reset; 503 mail not sent."""
            return NoStoreResponseUtil.apply(JSONResponse(await factor.reset(who, user_id)))

    return router
