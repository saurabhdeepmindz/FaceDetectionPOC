"""
@file     apps/admin_api/routers/auth/auth_router.py
@module   Access control
@description
  Auth routes of the admin API: POST /admin/v1/auth/login (step 1) and POST /admin/v1/auth/code (step 2).
  In plain words: thin: validate the body, call the service, set the cookies, answer; the services decide everything.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/routers/auth/auth_router.py
@lld-synced v0.1
@status   built
@story    US-LGN01-001, US-LGN01-002
@subtask  ST-LGN01-001-BE-01
@contract C-LGN01-01, C-LGN01-02
"""
from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse

from apps.admin_api.presenters.auth.auth_presenter import AuthPresenter
from apps.admin_api.schemas.auth.code_request_schema import CodeRequestSchema
from apps.admin_api.schemas.auth.login_request_schema import LoginRequestSchema
from apps.admin_api.utils.auth_cookie_util import STEP_ONE, AuthCookieUtil
from libs.accounts import CodeStepService, InvalidCodeException, InvalidCredentialsException, LoginFlowService

PREFIX = "/admin/v1/auth"


def _client(request: Request) -> str:
    return request.client.host if request.client else "unknown"


def build_auth_router(login: LoginFlowService, code_step: CodeStepService, cookies: AuthCookieUtil,
                      presenter: AuthPresenter | None = None) -> APIRouter:
    """
    @class auth_router
    @story US-LGN01-001, US-LGN01-002
    @subtask ST-LGN01-001-BE-01
    @contract C-LGN01-01, C-LGN01-02
    In plain words: builds the router from the services it is given (no globals), so a test or the app can give real or fake ones.
    @dependencies LoginFlowService, CodeStepService, AuthCookieUtil, AuthPresenter
    Class RTM: US-LGN01-001, US-LGN01-002 | ST-LGN01-001-BE-01 | C-LGN01-01, C-LGN01-02
    """
    view = presenter or AuthPresenter()
    router = APIRouter(prefix=PREFIX, tags=["auth"])

    @router.post("/login")
    async def login_route(body: LoginRequestSchema, request: Request) -> JSONResponse:
        """@method auth_router.login  Step 1: a right pair sets the one-time step-one cookie and answers mfa_required."""
        try:
            token = await login.start_sign_in(body.username, body.password, _client(request))
        except InvalidCredentialsException as refused:
            return JSONResponse(view.present_failure(refused.attempts_left), status_code=401)
        response = JSONResponse(view.present_step_one())
        cookies.set_step_one(response, token)
        return response

    @router.post("/code")
    async def code_route(body: CodeRequestSchema, request: Request) -> JSONResponse:
        """@method auth_router.submit_code  Step 2: a right code sets the session cookies and answers role and redirect_to."""
        try:
            done = await code_step.verify_and_sign_in(request.cookies.get(STEP_ONE["name"]), body.code, body.return_to, _client(request))
        except InvalidCodeException as refused:
            return JSONResponse(view.present_code_failure(refused.attempts_left), status_code=401)
        except InvalidCredentialsException as refused:
            return JSONResponse(view.present_failure(refused.attempts_left), status_code=401)
        response = JSONResponse(view.present_signed_in(done["role"], done["redirect_to"]))
        cookies.set_session(response, done["session"])
        return response

    return router
