"""
@file     libs/employees/services/test_enrollment_service.py
@module   Device API: enrolment
@description
  Tests of the enrolment store.
  In plain words: employee and face are written together; a failure undoes both; the old face stays unless the new one is written.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/employees/services/test_enrollment_service.py
@lld-synced v0.1
@status   built
@story    US-API01-005
@subtask  ST-API01-005-BE-09
"""

import asyncio

import pytest

from libs.common import BaseApiException, TenantScope
from libs.employees import EmployeeDeactivatedException, StoreCommand
from tests.security.helpers.memory_enrollment_kit import build_service

SCOPE = TenantScope.for_tenant("tenant-a", "key-1")


def command(name: str = "Asha Rao", vector=(0.1,) * 512, scope=SCOPE) -> StoreCommand:
    return StoreCommand(scope, "site-1", "E-100", name, {}, vector, "model-1", {"yaw": 1.0})


class TestEnrollmentService:
    """
    @class TestEnrollmentService
    @story US-API01-005
    @subtask ST-API01-005-BE-09
    In plain words: the tests of the enrolment store.
    """

    def test_new_employee_gets_version_one(self):
        """
        @tc TC-API01-005-J01
        @story US-API01-005
        """
        service, employees, _templates, uow = build_service()
        result = asyncio.run(service.store(command()))
        assert (result.template_version, result.created, result.replaced_version) == (1, True, None)
        assert len(employees.rows) == 1 and uow.scopes == [SCOPE]

    def test_replace_swaps_template(self):
        """
        @tc TC-API01-005-J02
        @story US-API01-005
        """
        service, employees, templates, _ = build_service()
        asyncio.run(service.store(command()))
        again = asyncio.run(service.store(command(name="Asha R. Rao", vector=(0.9,) * 512)))
        assert (again.template_version, again.created, again.replaced_version) == (2, False, 1)
        current = templates.current("e1")
        assert len(current) == 1 and current[0]["version"] == 2 and current[0]["vector"][0] == 0.9
        assert next(iter(employees.rows.values())).full_name == "Asha R. Rao"

    def test_rollback_on_failure(self):
        """
        @tc TC-API01-005-S01
        @story US-API01-005
        @owasp A04 AC-SEC-API-01-11
        """
        service, employees, templates, uow = build_service()
        asyncio.run(service.store(command()))
        templates.fail_on_add = True
        with pytest.raises(RuntimeError):
            asyncio.run(service.store(command(name="Changed", vector=(0.9,) * 512)))
        assert uow.rollbacks == 1
        assert next(iter(employees.rows.values())).full_name == "Asha Rao"  # the name change was undone too
        current = templates.current("e1")
        assert len(current) == 1 and current[0]["version"] == 1 and current[0]["vector"][0] == 0.1  # the old face is still current

    def test_first_enrolment_failure_leaves_nothing(self):
        """
        @tc TC-API01-005-P01
        @story US-API01-005
        """
        service, employees, templates, _ = build_service(fail_on_add=True)
        with pytest.raises(RuntimeError):
            asyncio.run(service.store(command()))
        assert employees.rows == {} and templates.rows == []

    def test_deactivated_employee_is_refused(self):
        """
        @tc TC-API01-005-J03
        @story US-API01-005
        """
        service, employees, templates, _ = build_service()
        asyncio.run(service.store(command()))
        employees.deactivate("tenant-a", "site-1", "E-100")
        with pytest.raises(EmployeeDeactivatedException) as seen:
            asyncio.run(service.store(command()))
        assert seen.value.http_status == 409 and isinstance(seen.value, BaseApiException)
        assert len(templates.current("e1")) == 1

    def test_other_tenant_is_a_separate_employee(self):
        """
        @tc TC-API01-005-P02
        @story US-API01-005
        """
        service, employees, _, _ = build_service()
        asyncio.run(service.store(command()))
        other = asyncio.run(service.store(command(scope=TenantScope.for_tenant("tenant-b", "key-2"))))
        assert other.created is True and len(employees.rows) == 2

    def test_command_has_no_image_field(self):
        """
        @tc TC-API01-005-P03
        @story US-API01-005
        """
        assert not {"image", "photo", "frames", "photos", "ir_image"} & set(StoreCommand.__dataclass_fields__)
