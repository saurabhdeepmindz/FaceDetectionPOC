"""
@file     libs/employees/repositories/employee_erasure/__init__.py
@module   Privacy
@description
  The door of the erasure repository.
  In plain words: the contract and the PostgreSQL version.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API07-003
@subtask  ST-API07-003-BE-03
"""
from libs.employees.repositories.employee_erasure.contract import EmployeeErasureRepository
from libs.employees.repositories.employee_erasure.database import EmployeeErasureDatabaseRepository

__all__ = ["EmployeeErasureDatabaseRepository", "EmployeeErasureRepository"]
