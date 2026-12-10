"""
@file     libs/employees/repositories/employee_erasure/contract.py
@module   Privacy
@description
  The contract of the erasure repository.
  In plain words: erase one person's rows and write the deletion record, inside the caller's session.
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
import uuid
from abc import ABC, abstractmethod


class EmployeeErasureRepository(ABC):
    """
    @class EmployeeErasureRepository
    @story US-API07-003
    @subtask ST-API07-003-BE-03
    In plain words: `find` gives the internal id of the person or None; `erase` removes the person and every face row and returns the deletion record id.
    @dependencies none
    Class RTM: US-API07-003 | ST-API07-003-BE-03 | no contract
    """

    @abstractmethod
    async def find(self, tenant_id: uuid.UUID, group_id: str, external_user_id: str) -> uuid.UUID | None:
        """The internal id of the person in this group, or None."""

    @abstractmethod
    async def identity_of(self, tenant_id: uuid.UUID, employee_uuid: uuid.UUID) -> tuple[str, str] | None:
        """(group id, outside id) of the person, or None."""

    @abstractmethod
    async def erase_all_faces(self, tenant_id: uuid.UUID) -> int:
        """Delete every face version of the tenant and every photo still held for an unfinished bulk upload, and set its people inactive (the rows stay for the record); return how many rows went."""

    @abstractmethod
    async def erase(self, tenant_id: uuid.UUID, employee_uuid: uuid.UUID, requested_by: str, channel: str) -> uuid.UUID:
        """Delete the face rows and the person, write the deletion record; return its id."""
