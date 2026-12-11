"""
@file     apps/admin_api/routers/monitoring/report_jobs_router.py
@module   Reports
@description
  The routes of the report jobs, their signed download links and their schedules.
  In plain words: `POST/GET /admin/v1/reports/jobs`, `GET .../jobs/{id}`, `POST .../jobs/{id}/link`, `GET /admin/v1/reports/download?token=` and `POST/GET/DELETE /admin/v1/reports/schedules`. All need the tenant Administrator, except the download, whose credential is the signed link.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.2.md
@pseudo-source none (R120)
@lld-synced v0.2
@status   built
@story    US-API06-013
@subtask  ST-API06-013-BE-08
@contract C-API06-02, C-API06-03
@owasp    A01 A03 A04 A09
"""
from collections.abc import Awaitable, Callable

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse, Response

from apps.admin_api.schemas.reports.report_job_schema import ReportJobSchema, ReportScheduleSchema
from apps.admin_api.utils.no_store_response_util import NoStoreResponseUtil
from libs.common import Principal
from libs.telemetry import ReportJobNotFoundException, ReportJobService

PREFIX = "/admin/v1/reports"


def build_report_jobs_router(service: ReportJobService, principal_of: Callable[[Request], Awaitable[Principal]]) -> APIRouter:
    """
    @class report_jobs_router
    @story US-API06-013
    @subtask ST-API06-013-BE-08
    @contract C-API06-02, C-API06-03
    @owasp A01 A03 A04 A09
    In plain words: every route but the download needs a signed-in person (the service decides the role and takes the tenant from the session); the download needs a good, unexpired signed link and gives the same 404 for every other case.
    @dependencies ReportJobService
    Class RTM: US-API06-013 | ST-API06-013-BE-08 | C-API06-02 | A01 A03 A04 A09
    """
    router = APIRouter(prefix=PREFIX, tags=["reports"])

    async def signed_in(request: Request) -> Principal:
        return await principal_of(request)

    signed_in.is_access_guard = True  # type: ignore[attr-defined]  # the route inventory reads this mark

    async def link_holder(request: Request) -> str:
        """The credential of the download is the signed link itself: a bad, changed or old one is the same 404 before anything is read."""
        token = request.query_params.get("token")
        if not service.link_is_good(token):
            raise ReportJobNotFoundException()
        return str(token)

    link_holder.is_access_guard = True  # type: ignore[attr-defined]

    @router.post("/jobs", status_code=201)
    async def request_job(body: ReportJobSchema, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method report_jobs_router.request_job  201 the queued job; 400 a bad type, day, gate or a period over 31 days; 403 any role but tenant Administrator; 409 TOO_MANY_REPORTS (3 waiting)."""
        return NoStoreResponseUtil.apply(JSONResponse(await service.request(who, body.as_query()), status_code=201))

    @router.get("/jobs")
    async def list_jobs(who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method report_jobs_router.list_jobs  200 the tenant's last 20 jobs, newest first; 403 any role but tenant Administrator."""
        return NoStoreResponseUtil.apply(JSONResponse({"jobs": await service.jobs(who)}))

    @router.get("/jobs/{job_id}")
    async def read_job(job_id: str, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method report_jobs_router.read_job  200 the job with its state; 403; 404 not the tenant's or not an id."""
        return NoStoreResponseUtil.apply(JSONResponse(await service.job(who, job_id)))

    @router.post("/jobs/{job_id}/link")
    async def make_link(job_id: str, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method report_jobs_router.make_link  200 a download path that works 10 minutes; 403; 404 the job is not done, has expired or is not the tenant's. The issue is recorded."""
        return NoStoreResponseUtil.apply(JSONResponse(await service.link(who, job_id)))

    @router.get("/download")
    async def download(token: str = Depends(link_holder)) -> Response:  # noqa: B008
        """@method report_jobs_router.download  200 the CSV attachment for a good link; 404 for a bad, changed, old or expired link (one answer). The download is recorded."""
        text, name = await service.download(token)
        return NoStoreResponseUtil.apply(Response(text.encode("utf-8"), media_type="text/csv; charset=utf-8", headers={"Content-Disposition": f'attachment; filename="{name}"'}))

    @router.post("/schedules", status_code=201)
    async def add_schedule(body: ReportScheduleSchema, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method report_jobs_router.add_schedule  201 the schedule (it first runs at the next 02:00 IST); 400 a bad type, rhythm, days or gate; 403; 409 TOO_MANY_REPORTS (5 schedules)."""
        return NoStoreResponseUtil.apply(JSONResponse(await service.add_schedule(who, body.as_query()), status_code=201))

    @router.get("/schedules")
    async def list_schedules(who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method report_jobs_router.list_schedules  200 the tenant's schedules; 403."""
        return NoStoreResponseUtil.apply(JSONResponse({"schedules": await service.schedules(who)}))

    @router.delete("/schedules/{schedule_id}", status_code=204)
    async def remove_schedule(schedule_id: str, who: Principal = Depends(signed_in)) -> Response:  # noqa: B008
        """@method report_jobs_router.remove_schedule  204 removed; 403; 404 not the tenant's."""
        await service.remove_schedule(who, schedule_id)
        return NoStoreResponseUtil.apply(Response(status_code=204))

    return router
