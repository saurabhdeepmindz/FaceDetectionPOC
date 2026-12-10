"""
@file     libs/employees/services/test_employee_erasure_service.py
@module   Privacy
@description
  Tests of the erasure service with in-memory stand-ins.
  In plain words: the person and the face rows go together, a record and an audit entry are written, a second call is not found, another tenant is not found, and only a Tenant Administrator may use the console door.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API07-001, US-API07-002, US-API07-003
@subtask  ST-API07-003-BE-06
"""
import asyncio
import uuid

import pytest

from libs.common import ForbiddenException, InvalidRequestException, Principal, RoleCode
from libs.employees import EmployeeErasureService, EmployeeNotFoundException

TENANT, OTHER = uuid.uuid4(), uuid.uuid4()
PERSON = uuid.uuid4()


class Unit:
    async def run(self, scope, steps):
        return [await step(None) for step in steps]


class Repo:
    def __init__(self):
        self.people = {(TENANT, "default", "E100"): PERSON, (TENANT, "north", "E100"): uuid.uuid4()}
        self.records = []

    def __call__(self, session):
        return self

    async def find(self, tenant, group, outside):
        return self.people.get((tenant, group, outside))

    async def identity_of(self, tenant, employee):
        return next(((g, o) for (t, g, o), v in self.people.items() if t == tenant and v == employee), None)

    async def erase(self, tenant, employee, by, channel):
        key = next(k for k, v in self.people.items() if v == employee)
        del self.people[key]
        record = uuid.uuid4()
        self.records.append((record, key, by, channel))
        return record


class Audit:
    def __init__(self):
        self.rows = []

    async def record(self, actor, action, target, result, tenant_id=None, details=None):
        self.rows.append((actor, target, result, tenant_id, details))


def run(coroutine):
    return asyncio.run(coroutine)


def make():
    repo, audit = Repo(), Audit()
    return EmployeeErasureService(Unit(), repo, audit), repo, audit


def admin(role=RoleCode.TENANT_ADMIN, tenant=TENANT):
    return Principal("user", "u-1", str(tenant), role, frozenset())


class TestDeviceDoor:
    def test_the_person_is_erased_and_a_record_and_an_audit_entry_are_written(self):
        """@tc TC-API07-001-P60"""
        service, repo, audit = make()
        record = run(service.erase_by_outside_id(TENANT, "fdk_1", "E100"))
        assert (TENANT, "default", "E100") not in repo.people and (TENANT, "north", "E100") in repo.people
        assert repo.records[0][0] == uuid.UUID(record) and repo.records[0][3] == "device"
        assert audit.rows[0][4] == {"event": "employee_data_erased", "channel": "device"} and audit.rows[0][3] == TENANT

    def test_a_group_picks_the_person_inside_that_group(self):
        """@tc TC-API07-001-P61"""
        service, repo, _ = make()
        run(service.erase_by_outside_id(TENANT, "fdk_1", "E100", "north"))
        assert (TENANT, "north", "E100") not in repo.people and (TENANT, "default", "E100") in repo.people

    def test_a_second_call_and_another_tenant_are_the_same_not_found(self):
        """@tc TC-API07-001-S60"""
        service, _, audit = make()
        run(service.erase_by_outside_id(TENANT, "fdk_1", "E100"))
        with pytest.raises(EmployeeNotFoundException):
            run(service.erase_by_outside_id(TENANT, "fdk_1", "E100"))
        with pytest.raises(EmployeeNotFoundException):
            run(service.erase_by_outside_id(OTHER, "fdk_2", "E100", "north"))
        assert len(audit.rows) == 1

    @pytest.mark.parametrize("outside", ["", "a b", "x" * 65, None, 7, "a/b"])
    def test_a_bad_id_is_refused_before_any_work(self, outside):
        """@tc TC-API07-001-S61"""
        service, repo, _ = make()
        with pytest.raises(InvalidRequestException):
            run(service.erase_by_outside_id(TENANT, "fdk_1", outside))
        assert repo.records == []

    def test_a_bad_group_is_refused(self):
        """@tc TC-API07-001-S62"""
        service, _, _ = make()
        with pytest.raises(InvalidRequestException):
            run(service.erase_by_outside_id(TENANT, "fdk_1", "E100", "bad group"))


class TestConsoleDoor:
    def test_a_tenant_administrator_erases_by_internal_id(self):
        """@tc TC-API07-002-P60"""
        service, repo, audit = make()
        record = run(service.erase_by_id(admin(), PERSON))
        assert repo.records[0][0] == uuid.UUID(record) and repo.records[0][3] == "console"
        assert audit.rows[0][4]["channel"] == "console"

    @pytest.mark.parametrize("role", [RoleCode.VIEWER, RoleCode.PLATFORM_SUPER_ADMIN])
    def test_other_roles_are_forbidden(self, role):
        """@tc TC-API07-002-S60"""
        service, repo, _ = make()
        with pytest.raises(ForbiddenException):
            run(service.erase_by_id(admin(role), PERSON))
        assert repo.records == []

    def test_another_tenants_person_and_an_unknown_one_are_not_found(self):
        """@tc TC-API07-002-S61"""
        service, repo, _ = make()
        with pytest.raises(EmployeeNotFoundException):
            run(service.erase_by_id(admin(tenant=OTHER), PERSON))
        with pytest.raises(EmployeeNotFoundException):
            run(service.erase_by_id(admin(), uuid.uuid4()))
        assert repo.records == []

    def test_a_platform_person_without_a_tenant_is_forbidden(self):
        """@tc TC-API07-002-S62"""
        service, _, _ = make()
        with pytest.raises(ForbiddenException):
            run(service.erase_by_id(Principal("user", "u-1", None, RoleCode.TENANT_ADMIN, frozenset()), PERSON))
