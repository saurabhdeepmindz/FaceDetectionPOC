"""
@file     libs/employees/repositories/face_template/contract.py
@module   Device API: enrolment
@description
  The contract of the face template repository.
  In plain words: a face is saved as a vector only; the old one is retired and the new one added in the same unit of work.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/employees/repositories/face_template/contract.py
@lld-synced v0.1
@status   built
@story    US-API01-004
@subtask  ST-API01-004-BE-08
"""
from typing import Any, Protocol


class FaceTemplateRepository(Protocol):
    """
    @class FaceTemplateRepository
    @story US-API01-004
    @subtask ST-API01-004-BE-08
    In plain words: `retire_current` switches the current face of a person off and returns its version (None when there was none);
    `add_current` saves the new face as the current one and returns its version. Both use the session of the open unit of work.
    @dependencies none
    Class RTM: US-API01-004 | ST-API01-004-BE-08 | no contract
    """

    async def retire_current(self, session: Any, employee_id: str) -> int | None: ...

    async def add_current(self, session: Any, employee_id: str, vector: tuple[float, ...], model_version: str, quality: dict) -> int: ...
