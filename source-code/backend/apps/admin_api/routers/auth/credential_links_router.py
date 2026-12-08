"""
@file     apps/admin_api/routers/auth/credential_links_router.py
@module   Session and credentials
@description
  The link check route of the admin API.
  In plain words: POST /admin/v1/auth/link/check takes the token from a link and answers with what it is for and the next step.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/routers/auth/credential_links_router.py
@lld-synced v0.1
@status   built
@story    US-LGN01-007
@subtask  ST-LGN01-007-BE-01
@contract C-LGN01-06
@owasp   A07 AC-SEC-LGN-01-07
"""
from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse

from apps.admin_api.presenters.session_cookie_presenter import SessionCookiePresenter
from apps.admin_api.schemas.auth.link_check_request_schema import LinkCheckRequestSchema
from apps.admin_api.schemas.auth.mfa_register_request_schema import MfaRegisterRequestSchema
from apps.admin_api.schemas.auth.set_password_request_schema import SetPasswordRequestSchema
from apps.admin_api.utils.auth_cookie_util import AuthCookieUtil
from apps.admin_api.utils.no_store_response_util import NoStoreResponseUtil
from libs.accounts import LinkCheckService, MfaEnrolmentService, SetPasswordService

PREFIX = "/admin/v1/auth"
FLOW_COOKIE = "__Secure-fdapi_link"
FLOW_COOKIE_PATH = "/admin/v1/auth"
FLOW_COOKIE_SECONDS = 900


def build_credential_links_router(check: LinkCheckService, cookies: SessionCookiePresenter, passwords: SetPasswordService | None = None,
                                  enrolment: MfaEnrolmentService | None = None, session_cookies: AuthCookieUtil | None = None) -> APIRouter:
    """
    @class credential_links_router
    @story US-LGN01-007
    @subtask ST-LGN01-007-BE-01
    @contract C-LGN01-06
    @owasp A07 AC-SEC-LGN-01-07
    In plain words: `POST /admin/v1/auth/password/set` (needs the flow cookie; answers `{next_step}`), `POST /admin/v1/auth/mfa/setup` (secret and otpauth address once) and
    `POST /admin/v1/auth/mfa/register` (first code; sets the session cookies) are added when their services are given. `POST /admin/v1/auth/link/check` gives `{purpose, next_step}`; the flow value goes only into an HttpOnly, Secure, SameSite=Strict cookie limited to the
    auth path and 15 minutes, never into the body. A bad body is 400 INVALID_REQUEST, a refused link 410 LINK_INVALID, too many calls 429. Nothing is cached by a browser.
    @dependencies LinkCheckService, SessionCookiePresenter (the one place that sets cookies)
    Class RTM: US-LGN01-007 | ST-LGN01-007-BE-01 | C-LGN01-06 | A07 AC-SEC-LGN-01-07
    """
    router = APIRouter(prefix=PREFIX, tags=["auth"])

    @router.post("/link/check")
    async def check_link(body: LinkCheckRequestSchema, request: Request) -> JSONResponse:
        source = request.client.host if request.client else "unknown"
        result = await check.check_link(body.token, source)
        response = JSONResponse({"purpose": result.purpose, "next_step": result.next_step}, headers={"Cache-Control": "no-store"})
        cookies.set_plain(response, FLOW_COOKIE, result.flow_value, FLOW_COOKIE_PATH, FLOW_COOKIE_SECONDS)
        return response

    if passwords is not None:
        @router.post("/password/set")
        async def set_password(body: SetPasswordRequestSchema, request: Request) -> JSONResponse:
            """@method credential_links_router.set_password  Needs the flow cookie; answers the next step and nothing else; never stored by a browser."""
            done = await passwords.set_password(request.cookies.get(FLOW_COOKIE), body.new_password)
            response = NoStoreResponseUtil.apply(JSONResponse(done))
            if done["next_step"] == "sign_in":
                response.delete_cookie(FLOW_COOKIE, path=FLOW_COOKIE_PATH, secure=True, httponly=True, samesite="strict")
            return response

    if enrolment is not None and session_cookies is not None:
        @router.post("/mfa/setup")
        async def start_mfa_setup(request: Request) -> JSONResponse:
            """@method credential_links_router.start_mfa_setup  Gives the secret and the otpauth address once."""
            return NoStoreResponseUtil.apply(JSONResponse(await enrolment.start_setup(request.cookies.get(FLOW_COOKIE))))

        @router.post("/mfa/register")
        async def register_mfa(body: MfaRegisterRequestSchema, request: Request) -> JSONResponse:
            """@method credential_links_router.register_mfa  A right first code sets the session cookies and answers role and redirect_to."""
            done = await enrolment.register(request.cookies.get(FLOW_COOKIE), body.code)
            response = NoStoreResponseUtil.apply(JSONResponse({"role": done["role"].name.lower(), "redirect_to": done["redirect_to"]}))
            session_cookies.set_session(response, done["session"])
            response.delete_cookie(FLOW_COOKIE, path=FLOW_COOKIE_PATH, secure=True, httponly=True, samesite="strict")
            return response

    return router
