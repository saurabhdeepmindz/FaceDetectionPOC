"""
@file     apps/admin_api/routers/employees/test_employee_erase_route.py
@module   Privacy
@description
  Tests of DELETE /admin/v1/employees/{id}.
  In plain words: a Tenant Administrator erases a person of their own tenant; a Viewer and a platform person are refused; a second call and another tenant's person are 404; the reply holds only the record id.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API07-002
@subtask  ST-API07-002-BE-02
"""
import asyncio
import uuid

import httpx
from fastapi import FastAPI, Request

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.routers.employees import build_employees_router
from libs.common import Principal, UnauthorizedException
from libs.employees import EmployeeConsoleService, EmployeeErasureService
from libs.employees.repositories.employee_console.fakes import MemoryEmployeeConsoleRepository
from tests.security.helpers.memory_key_repository import AuditCollector

T1 = uuid.UUID("aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa")
T2 = uuid.UUID("bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb")
PEOPLE = {"admin": (20001, T1), "other_admin": (20001, T2), "viewer": (20002, T1), "super": (10001, None)}


class Unit:
    async def run(self, scope, steps):
        return [await step(None) for step in steps]


class Erasing:
    """Stand-in repository over the in-memory employee list."""

    def __init__(self, source):
        self.source, self.records = source, []

    def __call__(self, session):
        return self

    async def find(self, tenant, group, outside):
        return next((uuid.UUID(r.id) for (t, _), r in self.source.rows.items() if t == tenant and r.group_id == group and r.employee_id == outside), None)

    async def identity_of(self, tenant, employee):
        row = self.source.rows.get((tenant, str(employee)))
        return None if row is None else (row.group_id, row.employee_id)

    async def erase(self, tenant, employee, by, channel):
        del self.source.rows[(tenant, str(employee))]
        record = uuid.uuid4()
        self.records.append(record)
        return record


def kit():
    repo = MemoryEmployeeConsoleRepository()
    row = repo.put(T1, "E-1001", "Asha Rao", "grp_main")
    erasing, audit = Erasing(repo), AuditCollector()
    service = EmployeeErasureService(Unit(), erasing, audit)

    async def principal_of(request: Request) -> Principal:
        who = PEOPLE.get(request.headers.get("X-Test-User", ""))
        if who is None:
            raise UnauthorizedException()
        return Principal(kind="user", subject_id="u-1", tenant_id=None if who[1] is None else str(who[1]), role=who[0])

    app = FastAPI()
    ErrorPresenter.register(app)
    app.include_router(build_employees_router(EmployeeConsoleService(Unit(), lambda s: repo, audit), principal_of, erasure=service))

    def delete(who, target):
        async def go():
            async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://t") as c:
                return await c.delete(f"/admin/v1/employees/{target}", headers={} if who is None else {"X-Test-User": who})

        return asyncio.run(go())

    return delete, row, erasing, audit


class TestEraseRoute:
    def test_an_administrator_erases_their_own_tenants_person(self):
        """@tc TC-API07-002-J60"""
        delete, row, erasing, audit = kit()
        reply = delete("admin", row.id)
        assert reply.status_code == 200 and reply.headers["cache-control"] == "no-store"
        assert reply.json() == {"deletion_record_id": str(erasing.records[0])}
        assert len(audit.entries) == 1

    def test_a_second_call_and_another_tenants_administrator_are_404(self):
        """@tc TC-API07-002-S63"""
        delete, row, _, _ = kit()
        assert delete("other_admin", row.id).status_code == 404
        assert delete("admin", row.id).status_code == 200
        assert delete("admin", row.id).status_code == 404

    def test_a_viewer_and_a_platform_person_are_403_and_no_session_is_401(self):
        """@tc TC-API07-002-S64"""
        delete, row, erasing, _ = kit()
        assert delete("viewer", row.id).status_code == 403
        assert delete("super", row.id).status_code == 403
        assert delete(None, row.id).status_code == 401
        assert erasing.records == []

    def test_a_path_that_is_not_an_id_is_a_standard_failure(self):
        """@tc TC-API07-002-S65"""
        delete, _, _, _ = kit()
        assert delete("admin", "not-a-uuid").status_code in (400, 422)
