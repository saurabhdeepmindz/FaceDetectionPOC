"""
@file     libs/bulk_upload/services/bulk_upload_service.py
@module   Bulk upload
@description
  Starts a bulk upload (photos plus a CSV list) and serves the job with its report.
  In plain words: the list is checked row by row and every row problem goes to the report; only a whole-call problem (too many photos, bad header, bad photo) refuses the upload; photos are sealed and kept only until their row is processed.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN03-003, US-TEN03-004
@subtask  ST-TEN03-003-BE-03
@contract C-TEN03-03
@owasp   A01 A03 A04 AC-SEC-TEN-10-02
"""
import csv
import io
import re
import uuid
from collections.abc import Callable
from typing import Any

from libs.audit import AuditAction
from libs.bulk_upload.errors.upload_job_not_found_exception import UploadJobNotFoundException
from libs.bulk_upload.repositories.upload_job.contract import NewRow, RowView, UploadJobRepository
from libs.common import (
    BaseApiException,
    ForbiddenException,
    InvalidRequestException,
    Principal,
    RoleCode,
    TenantScope,
)

MAX_PHOTOS = 500
MAX_PHOTO_CHARS = 12 * 1024 * 1024 * 4 // 3 + 4
MAX_LIST_CHARS = 400_000
EMPLOYEE_FORM = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:@-]{0,63}\Z", re.ASCII)
NAME_FORM = re.compile(r"[^\x00-\x1f\x7f<>]{1,100}\Z")
PHOTO_NAME = re.compile(r"([A-Za-z0-9][A-Za-z0-9._:@-]{0,63})\.(?:jpe?g|png)\Z", re.ASCII | re.IGNORECASE)
BASE64_FORM = re.compile(r"(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?\Z", re.ASCII)
HEADER = ["employee_id", "name", "group"]
FORMULA_START = ("=", "+", "-", "@")
HINTS = {
    "LIST_ROW_INVALID": "Check this row of the list: employee ID, name and group, each as plain text.",
    "GROUP_NOT_FOUND": "This group is not one of your active groups. Use its name or ID from Sites and Groups.",
    "DUPLICATE_IN_LIST": "This employee ID is already in an earlier row of the list for this group.",
    "DUPLICATE_ID": "This employee ID already exists in this group.",
    "NO_PHOTO": "No photo is named after this employee ID.",
    "PHOTO_WITHOUT_ROW": "No row of the list has this employee ID.",
}


class TooManyPhotosException(BaseApiException):
    """400 TOO_MANY_PHOTOS: more than 500 photos in one upload; no job is made."""

    code = "TOO_MANY_PHOTOS"
    http_status = 400
    message = "Too many photos for one upload."


class BulkUploadService:
    """
    @class BulkUploadService
    @story US-TEN03-003, US-TEN03-004
    @subtask ST-TEN03-003-BE-03
    @contract C-TEN03-03
    @owasp A01 A03 A04 AC-SEC-TEN-10-02
    In plain words: `start` answers the job at once (state queued, or done when no row can be processed); `job` answers the job and its report. Administrator only; a job of another tenant is the same 404 as an unknown one.
    @dependencies UnitOfWorkService, UploadJobRepository, the secret cipher, audit writer
    Class RTM: US-TEN03-003, US-TEN03-004 | ST-TEN03-003-BE-03 | C-TEN03-03 | A01 A03 A04 AC-SEC-TEN-10-02
    """

    def __init__(self, unit: Any, bound: Callable[[Any], UploadJobRepository], cipher: Any, audit: Any) -> None:
        self._unit, self._bound, self._cipher, self._audit = unit, bound, cipher, audit

    def assert_may_change(self, actor: Principal) -> None:
        self._tenant(actor)

    async def start(self, actor: Principal, list_csv: object, photos: object) -> dict[str, Any]:
        tenant = self._tenant(actor)
        files = _photos(photos)
        records = _records(list_csv)
        scope = TenantScope.for_tenant(str(tenant), str(actor.subject_id))
        job_id = uuid.uuid4()
        state: dict[str, Any] = {}

        async def make(session: Any) -> None:
            repo = self._bound(session)
            groups = await repo.groups(tenant)
            ids = [r[0].strip() for r in records if r and EMPLOYEE_FORM.match(r[0].strip())]
            rows = self._rows(records, files, groups, await repo.existing(tenant, ids), job_id)
            await repo.create(tenant, job_id, str(actor.subject_id), rows)
            state["view"] = await repo.get(tenant, job_id)
            state["refused"] = sum(1 for r in rows if r.result == "refused")

        await self._unit.run(scope, [make])
        view = state["view"]
        await self._audit.record(actor=actor.subject_id, action=AuditAction.ADMIN_ACTION, target=str(job_id), result="success", tenant_id=tenant,
                                 details={"event": "bulk_upload_started", "total": view.total, "refused_at_start": state["refused"]})
        return _job(view)

    async def job(self, actor: Principal, job_id: uuid.UUID) -> dict[str, Any]:
        tenant = self._tenant(actor)
        state: dict[str, Any] = {}

        async def read(session: Any) -> None:
            repo = self._bound(session)
            state["view"] = await repo.get(tenant, job_id)
            state["rows"] = await repo.rows(tenant, job_id) if state["view"] is not None else []

        await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [read])
        if state["view"] is None:
            raise UploadJobNotFoundException()
        return {**_job(state["view"]), "rows": [_row(r) for r in state["rows"]]}

    def _rows(self, records: list[list[str]], files: dict[str, str], groups: list[tuple[str, str, str]], existing: set[tuple[str, str]], job_id: uuid.UUID) -> list[NewRow]:
        by_id = {g[0]: g for g in groups}
        by_name = {_key(g[1]): g for g in groups}
        seen: set[tuple[str, str]] = set()
        listed = {r[0].strip() for r in records if r}
        out: list[NewRow] = []
        for number, cells in enumerate(records, 1):
            fields = [c.strip() for c in cells]
            if len(fields) != 3 or any(f.startswith(FORMULA_START) for f in fields) or not EMPLOYEE_FORM.match(fields[0]) or not NAME_FORM.match(fields[1]) or fields[2] == "":
                out.append(_refused(number, fields, "LIST_ROW_INVALID"))
                continue
            employee_id, name, group_ref = fields
            group = by_id.get(group_ref) or by_name.get(_key(group_ref))
            if group is None or group[2] != "active":
                out.append(_refused(number, fields, "GROUP_NOT_FOUND"))
            elif (group[0], employee_id) in seen:
                out.append(NewRow(number, employee_id, name, group[0], "refused", "DUPLICATE_IN_LIST", HINTS["DUPLICATE_IN_LIST"], None))
            elif (group[0], employee_id) in existing:
                seen.add((group[0], employee_id))
                out.append(NewRow(number, employee_id, name, group[0], "refused", "DUPLICATE_ID", HINTS["DUPLICATE_ID"], None))
            elif employee_id not in files:
                seen.add((group[0], employee_id))
                out.append(NewRow(number, employee_id, name, group[0], "refused", "NO_PHOTO", HINTS["NO_PHOTO"], None))
            else:
                seen.add((group[0], employee_id))
                out.append(NewRow(number, employee_id, name, group[0], "pending", None, None, self._cipher.encrypt(files[employee_id], f"{job_id}:{number}")))
        number = len(records)
        for stem in sorted(set(files) - listed):
            number += 1
            out.append(NewRow(number, stem, "", "", "refused", "PHOTO_WITHOUT_ROW", HINTS["PHOTO_WITHOUT_ROW"], None))
        return out

    @staticmethod
    def _tenant(actor: Principal) -> uuid.UUID:
        try:
            role = int(actor.role)
            tenant = uuid.UUID(str(actor.tenant_id))
        except (TypeError, ValueError):
            raise ForbiddenException("no_tenant") from None
        if role != int(RoleCode.TENANT_ADMIN):
            raise ForbiddenException("role_not_allowed")
        return tenant


def _key(text: str) -> str:
    return "".join(text.lower().split())


def _refused(number: int, fields: list[str], code: str) -> NewRow:
    first = fields[0] if fields and EMPLOYEE_FORM.match(fields[0]) and not fields[0].startswith(FORMULA_START) else "-"
    name = fields[1] if len(fields) > 1 and NAME_FORM.match(fields[1]) and not fields[1].startswith(FORMULA_START) else ""
    return NewRow(number, first, name, "", "refused", code, HINTS[code], None)


def _photos(photos: object) -> dict[str, str]:
    """photo file name -> plain base64, keyed by the employee ID in the file name. A whole-call problem is a refusal; no job is made."""
    if not isinstance(photos, list):
        raise InvalidRequestException([("photos", "invalid")])
    if len(photos) > MAX_PHOTOS:
        raise TooManyPhotosException()
    out: dict[str, str] = {}
    for index, item in enumerate(photos):
        name, image = (item.get("name"), item.get("image")) if isinstance(item, dict) else (None, None)
        found = PHOTO_NAME.match(name) if isinstance(name, str) else None
        if found is None:
            raise InvalidRequestException([(f"photos[{index}].name", "invalid")])
        if not isinstance(image, str) or image == "" or len(image) > MAX_PHOTO_CHARS or BASE64_FORM.match(image) is None:
            raise InvalidRequestException([(f"photos[{index}].image", "invalid")])
        if found.group(1) in out:
            raise InvalidRequestException([(f"photos[{index}].name", "duplicate")])
        out[found.group(1)] = image
    return out


def _records(list_csv: object) -> list[list[str]]:
    if not isinstance(list_csv, str) or list_csv.strip() == "" or len(list_csv) > MAX_LIST_CHARS or "\x00" in list_csv:
        raise InvalidRequestException([("list", "invalid")])
    try:
        table = [row for row in csv.reader(io.StringIO(list_csv.lstrip("\ufeff"))) if any(c.strip() for c in row)]
    except csv.Error:
        raise InvalidRequestException([("list", "invalid")]) from None
    if not table or [c.strip().lower() for c in table[0]] != HEADER:
        raise InvalidRequestException([("list", "bad_header")])
    if len(table) - 1 > MAX_PHOTOS:
        raise InvalidRequestException([("list", "too_long")])
    if len(table) == 1:
        raise InvalidRequestException([("list", "empty")])
    return table[1:]


def _job(view: Any) -> dict[str, Any]:
    return {"job_id": view.id, "state": view.state, "total": view.total, "processed": view.processed, "accepted": view.accepted, "refused": view.refused}


def _row(row: RowView) -> dict[str, Any]:
    return {"row_no": row.row_no, "employee_id": row.employee_id, "name": row.name, "result": row.result, "reason_code": row.reason_code, "hint": row.hint}
