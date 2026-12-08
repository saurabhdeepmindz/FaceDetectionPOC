"""
@file     libs/employees/services/enrollment_service.py
@module   Device API: enrolment
@description
  Stores an enrolment: opens one unit of work for the tenant, locks or creates the employee, retires the old template and adds the new one.
  In plain words: employee and face are written together or not at all; a refused photo never reaches this class, so the old face stays.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/employees/services/enrollment_service.py
@lld-synced v0.1
@status   built
@story    US-API01-005
@subtask  ST-API01-005-BE-06
@contract C-API01-01
@owasp   A04 AC-SEC-API-01-11
"""

from typing import Any

from libs.employees.errors.employee_deactivated_exception import EmployeeDeactivatedException
from libs.employees.ports.enrollment_port import EnrollResult, StoreCommand, TemplateWriter
from libs.employees.repositories.employee.contract import EmployeeRecord, EmployeeRepository


class EnrollmentService:
    """
    @class EnrollmentService
    @story US-API01-005
    @subtask ST-API01-005-BE-06
    @contract C-API01-01
    @owasp A04 AC-SEC-API-01-11
    In plain words: `store(command)` runs the three writes as steps of one unit of work (`UnitOfWorkService.run`); any failure
    rolls both rows back. Images are not an input of this class.
    @dependencies UnitOfWorkService, EmployeeRepository, TemplateWriter
    Class RTM: US-API01-005 | ST-API01-005-BE-06 | C-API01-01 | A04 AC-SEC-API-01-11
    """

    def __init__(self, unit_of_work: Any, employees: EmployeeRepository, templates: TemplateWriter) -> None:
        self._uow, self._employees, self._templates = unit_of_work, employees, templates

    async def store(self, command: StoreCommand) -> EnrollResult:
        """
        @method EnrollmentService.store
        @story US-API01-005
        Steps 1 to 6 of the LLD: one unit of work for the tenant of the key; lock; upsert; replace the template; commit; result.
        """
        state: dict[str, Any] = {}

        async def upsert(session: Any) -> None:
            state["employee"], state["created"] = await self._upsert_employee(session, command)

        async def replace(session: Any) -> None:
            state["old"], state["new"] = await self._replace_template(session, command, state["employee"])

        await self._uow.run(command.scope, [upsert, replace])
        return EnrollResult(template_version=state["new"], created=state["created"], replaced_version=state["old"])

    async def _upsert_employee(self, session: Any, command: StoreCommand) -> tuple[EmployeeRecord, bool]:
        """
        @method EnrollmentService._upsert_employee
        @story US-API01-005
        Found and deactivated: refused. Found: name and details updated. Missing: created.
        """
        found = await self._employees.get_for_update(session, command.scope, command.group_id, command.external_user_id)
        if found is None:
            made = await self._employees.create(session, command.scope, command.group_id, command.external_user_id, command.full_name, command.metadata)
            return made, True
        if not found.active:
            raise EmployeeDeactivatedException("Contact the administrator.")
        return await self._employees.update_details(session, command.scope, found.id, command.full_name, command.metadata), False

    async def _replace_template(self, session: Any, command: StoreCommand, employee: EmployeeRecord) -> tuple[int | None, int]:
        """
        @method EnrollmentService._replace_template
        @story US-API01-005
        Marks the old template not current and writes the new one as current with the model version and the quality figures.
        """
        old = await self._templates.retire_current(session, employee.id)
        new = await self._templates.add_current(session, employee.id, command.vector, command.model_version, command.quality)
        return old, new
