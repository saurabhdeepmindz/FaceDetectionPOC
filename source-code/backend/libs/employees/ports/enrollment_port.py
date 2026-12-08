"""
@file     libs/employees/ports/enrollment_port.py
@module   Device API: enrolment
@description
  The port of the enrolment store: one call that writes the employee and the face template together, and the command and result it uses.
  In plain words: the pipeline stores through this port; the command holds the template vector, never a photo.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/employees/ports/enrollment_port.py
@lld-synced v0.1
@status   built
@story    US-API01-005
@subtask  ST-API01-005-BE-05
@contract C-API01-01
"""

from dataclasses import dataclass, field
from typing import Any, Protocol

from libs.common import TenantScope


@dataclass(frozen=True)
class StoreCommand:
    """What the store needs. There is no image field: only the template vector and the figures of the photo gate."""

    scope: TenantScope
    group_id: str
    external_user_id: str
    full_name: str
    metadata: dict
    vector: tuple[float, ...]
    model_version: str
    quality: dict = field(default_factory=dict)


@dataclass(frozen=True)
class EnrollResult:
    """The outcome of the store: the new template version, whether the employee was new, and the replaced version (or None)."""

    template_version: int
    created: bool
    replaced_version: int | None = None


class TemplateWriter(Protocol):
    """The two template writes the store needs (the full repository contract arrives with the template repository card)."""

    async def retire_current(self, session: Any, employee_id: str) -> int | None: ...

    async def add_current(self, session: Any, employee_id: str, vector: tuple[float, ...], model_version: str, quality: dict) -> int: ...


class EnrollmentPort(Protocol):
    """
    @class EnrollmentPort
    @story US-API01-005
    @subtask ST-API01-005-BE-05
    @contract C-API01-01
    In plain words: `store(command)` writes employee and template in one unit of work and returns an `EnrollResult`.
    @dependencies StoreCommand, EnrollResult
    Class RTM: US-API01-005 | ST-API01-005-BE-05 | C-API01-01
    """

    async def store(self, command: StoreCommand) -> EnrollResult: ...
