"""
@file     libs/employees/repositories/employee/__init__.py
@module   Device API: enrolment
@description
  The door of the employee repository: the contract and the database class.
  In plain words: other code imports both from here.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/employees/repositories/employee/__init__.py
@lld-synced v0.1
@status   built
@story    US-API01-005
@subtask  ST-API01-005-BE-04
"""
from libs.employees.repositories.employee.contract import EmployeeRecord, EmployeeRepository
from libs.employees.repositories.employee.database import DatabaseEmployeeRepository

__all__ = ["DatabaseEmployeeRepository", "EmployeeRecord", "EmployeeRepository"]
