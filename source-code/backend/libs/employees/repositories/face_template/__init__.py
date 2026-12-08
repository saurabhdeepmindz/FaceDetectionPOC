"""
@file     libs/employees/repositories/face_template/__init__.py
@module   Device API: enrolment
@description
  The door of the face template repository.
  In plain words: other code imports the contract and the database class from here.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/employees/repositories/face_template/__init__.py
@lld-synced v0.1
@status   built
@story    US-API01-004
@subtask  ST-API01-004-BE-10
"""
from libs.employees.repositories.face_template.contract import FaceTemplateRepository
from libs.employees.repositories.face_template.database import DatabaseFaceTemplateRepository

__all__ = ["DatabaseFaceTemplateRepository", "FaceTemplateRepository"]
