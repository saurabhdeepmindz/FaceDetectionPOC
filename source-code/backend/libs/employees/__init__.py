"""
@file     libs/employees/__init__.py
@module   employees
@description
  The public door of the employees library: the store port, its command and result, the repository contract and the service.
  In plain words: other code imports only from here.
@author   Project team
@version  0.2.0
@since    2026-12-05
@status   built
"""
from libs.employees.errors.employee_deactivated_exception import EmployeeDeactivatedException
from libs.employees.errors.employee_not_found_exception import EmployeeNotFoundException
from libs.employees.ports.enrollment_port import EnrollmentPort, EnrollResult, StoreCommand, TemplateWriter
from libs.employees.repositories.employee.contract import EmployeeRecord, EmployeeRepository
from libs.employees.repositories.employee.database import DatabaseEmployeeRepository
from libs.employees.repositories.employee_console import (
           EmployeeConsoleDatabaseRepository,
           EmployeeConsoleRepository,
           EmployeeRow,
)
from libs.employees.repositories.employee_erasure import (
           EmployeeErasureDatabaseRepository,
           EmployeeErasureRepository,
)
from libs.employees.repositories.face_template.database import DatabaseFaceTemplateRepository
from libs.employees.services.employee_console_service import EmployeeConsoleService
from libs.employees.services.employee_erasure_service import EmployeeErasureService
from libs.employees.services.employee_photo_service import ConsoleEnrolCommand, EmployeePhotoService
from libs.employees.services.enrollment_service import EnrollmentService

__all__ = ['ConsoleEnrolCommand', 'DatabaseEmployeeRepository', 'DatabaseFaceTemplateRepository', 'EmployeeConsoleDatabaseRepository', 'EmployeeConsoleRepository', 'EmployeeConsoleService', 'EmployeeDeactivatedException', 'EmployeeErasureDatabaseRepository', 'EmployeeErasureRepository', 'EmployeeErasureService', 'EmployeePhotoService', 'EmployeeNotFoundException', 'EmployeeRow', 'EmployeeRecord', 'EmployeeRepository', 'EnrollResult', 'EnrollmentPort', 'EnrollmentService',
           'StoreCommand', 'TemplateWriter']
