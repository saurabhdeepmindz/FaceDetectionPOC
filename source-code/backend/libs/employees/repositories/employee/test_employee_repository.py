"""
@file     libs/employees/repositories/employee/test_employee_repository.py
@module   Device API: enrolment
@description
  Tests of the employee model and repository (statements checked, no database).
  In plain words: the tenant is in every statement, the row is locked, a duplicate is a conflict, a platform scope is refused.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/employees/repositories/employee/test_employee_repository.py
@lld-synced v0.1
@status   built
@story    US-API01-005
@subtask  ST-API01-005-BE-03
"""
import asyncio
import uuid

import pytest
from sqlalchemy.dialects import postgresql
from sqlalchemy.exc import IntegrityError

from libs.common import TenantScope
from libs.employees.errors.duplicate_employee_exception import DuplicateEmployeeException
from libs.employees.models.employee_model import EmployeeModel
from libs.employees.repositories.employee import DatabaseEmployeeRepository, EmployeeRecord

TENANT = str(uuid.uuid4())
SCOPE = TenantScope.for_tenant(TENANT, "key-1")
REPO = DatabaseEmployeeRepository()


def _row(active=True):
    return EmployeeModel(id=uuid.uuid4(), tenant_id=uuid.UUID(TENANT), group_id="g", external_user_id="u1", full_name="Asha", attributes={"a": "1"}, is_active=active)


class _Result:
    def __init__(self, row):
        self.row = row

    def scalar_one_or_none(self):
        return self.row


class _Session:
    def __init__(self, row=None, fail=False):
        self.row, self.fail, self.statements, self.added, self.flushed = row, fail, [], [], 0

    async def execute(self, stmt):
        self.statements.append(stmt)
        return _Result(self.row)

    def add(self, obj):
        self.added.append(obj)

    async def flush(self):
        self.flushed += 1
        if self.fail:
            raise IntegrityError("insert", {}, Exception("duplicate key"))

    def sql(self):
        c = self.statements[-1].compile(dialect=postgresql.dialect())
        return str(c), c.params


class TestEmployeeRepository:
    """
    @class TestEmployeeRepository
    @story US-API01-005
    @subtask ST-API01-005-BE-03
    @owasp A01 AC-SEC-API-01-16
    In plain words: the tests of this piece (supporting, no TC id).
    """

    def test_table_has_the_columns_the_search_reads_and_a_unique_outside_id(self):
        """
        @tc -
        @story US-API01-005
        """
        table = EmployeeModel.__table__
        assert {"tenant_id", "group_id", "external_user_id", "full_name", "metadata", "is_active"} <= set(table.columns.keys())
        unique = [c for c in table.constraints if c.name == "uq_employees_outside_id"]
        assert [col.name for col in unique[0].columns] == ["tenant_id", "group_id", "external_user_id"]

    def test_lookup_locks_the_row_and_filters_by_tenant_group_and_outside_id(self):
        """
        @tc -
        @story US-API01-005
        @owasp A01 AC-SEC-API-01-16
        """
        session = _Session(_row())
        found = asyncio.run(REPO.get_for_update(session, SCOPE, "g", "u1"))
        assert isinstance(found, EmployeeRecord) and (found.external_user_id, found.active) == ("u1", True)
        text, params = session.sql()
        assert "FOR UPDATE" in text and "employees.tenant_id" in text and "employees.group_id" in text
        assert uuid.UUID(TENANT) in params.values() and "u1" in params.values()

    def test_lookup_of_a_missing_employee_is_none(self):
        """
        @tc -
        @story US-API01-005
        """
        assert asyncio.run(REPO.get_for_update(_Session(None), SCOPE, "g", "nobody")) is None

    def test_a_deactivated_employee_is_reported_inactive(self):
        """
        @tc -
        @story US-API01-005
        """
        assert asyncio.run(REPO.get_for_update(_Session(_row(active=False)), SCOPE, "g", "u1")).active is False

    def test_create_adds_one_active_row_for_the_scope_tenant(self):
        """
        @tc -
        @story US-API01-005
        """
        session = _Session()
        made = asyncio.run(REPO.create(session, SCOPE, "g", "u2", "Ravi", {"dept": "x"}))
        row = session.added[0]
        assert session.flushed == 1 and row.tenant_id == uuid.UUID(TENANT) and row.is_active is True and row.attributes == {"dept": "x"}
        assert (made.group_id, made.external_user_id, made.full_name, made.active) == ("g", "u2", "Ravi", True)

    def test_a_second_create_of_the_same_id_is_a_conflict(self):
        """
        @tc -
        @story US-API01-005
        """
        with pytest.raises(DuplicateEmployeeException) as caught:
            asyncio.run(REPO.create(_Session(fail=True), SCOPE, "g", "u1", "Asha", {}))
        assert (caught.value.code, caught.value.http_status) == ("DUPLICATE_EMPLOYEE", 409)

    def test_update_changes_name_and_details_of_the_locked_row_in_this_tenant(self):
        """
        @tc -
        @story US-API01-005
        @owasp A01 AC-SEC-API-01-16
        """
        row, session = _row(), _Session(None)
        session.row = row
        done = asyncio.run(REPO.update_details(session, SCOPE, str(row.id), "Asha K", {"b": "2"}))
        assert (row.full_name, row.attributes, done.full_name) == ("Asha K", {"b": "2"}, "Asha K")
        text, params = session.sql()
        assert "FOR UPDATE" in text and "employees.tenant_id" in text and uuid.UUID(TENANT) in params.values()

    def test_update_of_an_employee_of_another_tenant_finds_nothing(self):
        """
        @tc -
        @story US-API01-005
        @owasp A01 AC-SEC-API-01-16
        """
        with pytest.raises(LookupError):
            asyncio.run(REPO.update_details(_Session(None), SCOPE, str(uuid.uuid4()), "X", {}))

    def test_a_platform_scope_is_refused_before_any_statement(self):
        """
        @tc -
        @story US-API01-005
        """
        session = _Session()
        with pytest.raises(ValueError, match="tenant"):
            asyncio.run(REPO.get_for_update(session, TenantScope.platform_wide("ops"), "g", "u1"))
        assert session.statements == []
