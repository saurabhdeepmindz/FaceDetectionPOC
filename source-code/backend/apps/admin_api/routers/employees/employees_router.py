"""
@file     apps/admin_api/routers/employees/employees_router.py
@module   Admin API
@description
  The employee routes of the console.
  In plain words: GET lists with search, filters, sort and paging (an Administrator or a Viewer of the tenant); PUT edits; PATCH deactivates or reactivates. Only an Administrator changes; nothing is cached by a browser; no face data is ever in a reply.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN02-001, US-TEN02-002, US-TEN02-003
@subtask  ST-TEN02-002-BE-02
@contract C-TEN02-01
@owasp   A01 A03 AC-SEC-TEN-09-04
"""
import uuid
from collections.abc import Awaitable, Callable

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse

from apps.admin_api.schemas.employees.employee_schema import (
    EmployeeEditSchema,
    EmployeeEnrolSchema,
    EmployeePhotoSchema,
    EmployeeStateSchema,
)
from apps.admin_api.utils.no_store_response_util import NoStoreResponseUtil
from libs.common import InvalidRequestException, Principal, TenantScope
from libs.database import IdempotencyGuard
from libs.employees import EmployeeConsoleService, EmployeeErasureService, EmployeePhotoService

PREFIX = "/admin/v1/employees"
KEY_HEADER = "Idempotency-Key"


def build_employees_router(employees: EmployeeConsoleService, principal_of: Callable[[Request], Awaitable[Principal]], photos: EmployeePhotoService | None = None,
                           guard: IdempotencyGuard | None = None, erasure: EmployeeErasureService | None = None) -> APIRouter:
    """
    @class employees_router
    @story US-TEN02-001, US-TEN02-002, US-TEN02-003
    @subtask ST-TEN02-002-BE-02
    @contract C-TEN02-01
    @owasp A01 A03 AC-SEC-TEN-09-04
    In plain words: a signed-in person is needed for every route; the service decides the role and the tenant again; the employee in the path is the internal id (a UUID), so two groups may use the same employee ID.
    @dependencies EmployeeConsoleService
    Class RTM: US-TEN02-001, US-TEN02-002, US-TEN02-003 | ST-TEN02-002-BE-02 | C-TEN02-01 | A01 A03 AC-SEC-TEN-09-04
    """
    router = APIRouter(prefix=PREFIX, tags=["employees"])

    async def signed_in(request: Request) -> Principal:
        return await principal_of(request)

    signed_in.is_access_guard = True  # type: ignore[attr-defined]  # the route inventory reads this mark

    @router.get("")
    async def list_employees(q: str = "", state: str = "all", group_id: str | None = None, sort: str = "employee_id", order: str = "asc", limit: str | None = None,  # noqa: PLR0913
                             cursor: str | None = None, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method employees_router.list_employees  200 `{items, next_cursor}`; 400 a bad parameter, named; 403 a platform person; no face data in any item."""
        return NoStoreResponseUtil.apply(JSONResponse(await employees.list_employees(who, q=q, state=state, group_id=group_id, sort=sort, order=order, limit=limit, cursor=cursor)))

    @router.put("/{employee_id}")
    async def edit_employee(employee_id: uuid.UUID, body: EmployeeEditSchema, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method employees_router.edit_employee  200 the employee; 400 a bad value, named; 403 not an Administrator; 404 not in the tenant; 409 hint changed or id_in_group."""
        return NoStoreResponseUtil.apply(JSONResponse(await employees.edit(who, employee_id, body.name, body.group_id, body.custom_details, body.version)))

    @router.patch("/{employee_id}")
    async def change_state(employee_id: uuid.UUID, body: EmployeeStateSchema, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method employees_router.change_state  200 the employee; 400 a bad state; 403 not an Administrator; 404 not in the tenant; 409 hint invalid_transition."""
        return NoStoreResponseUtil.apply(JSONResponse(await employees.set_active(who, employee_id, body.state)))

    if erasure is not None:
        @router.delete("/{employee_id}")
        async def erase_employee(employee_id: uuid.UUID, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
            """@method employees_router.erase_employee  200 `{deletion_record_id}`; 403 not an Administrator; 404 not in the tenant (also a second call). Removes the person and every face version for good."""
            return NoStoreResponseUtil.apply(JSONResponse({"deletion_record_id": await erasure.erase_by_id(who, employee_id)}))

    if photos is not None and guard is not None:
        once = guard

        async def run_once(request: Request, who: Principal, body: dict, act: Callable[[], Awaitable[dict]]) -> dict:
            photos.assert_may_change(who)
            key = request.headers.get(KEY_HEADER)
            if key is None:
                raise InvalidRequestException([(KEY_HEADER, "required")])
            payload, _ = await once.run_once(TenantScope.for_tenant(str(who.tenant_id), str(who.subject_id)), key, body, act)
            return payload

        @router.post("", status_code=201)
        async def enrol_employee(body: EmployeeEnrolSchema, request: Request, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
            """@method employees_router.enrol_employee  201 the employee; 400 a bad value or no Idempotency-Key; 403 not an Administrator; 409 hint duplicate_id; 422 the photo was refused (code and hint); 503 no enrolment pipeline. The same key and body twice gives the first answer."""
            async def act() -> dict:
                return await photos.enrol(who, body.employee_id, body.name, body.group_id, body.custom_details, body.image)

            return NoStoreResponseUtil.apply(JSONResponse(await run_once(request, who, body.model_dump(mode="json"), act), status_code=201))

        @router.put("/{employee_id}/photo")
        async def replace_photo(employee_id: uuid.UUID, body: EmployeePhotoSchema, request: Request, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
            """@method employees_router.replace_photo  200 the employee; 400 a bad photo or no Idempotency-Key; 403 not an Administrator; 404 not in the tenant; 409 hint deactivated; 422 the photo was refused (the old face stays); 503 no enrolment pipeline."""
            async def act() -> dict:
                return await photos.replace(who, employee_id, body.image)

            return NoStoreResponseUtil.apply(JSONResponse(await run_once(request, who, {"employee": str(employee_id), **body.model_dump(mode="json")}, act)))

    return router
