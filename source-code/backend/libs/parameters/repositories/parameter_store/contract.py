"""
@file     libs/parameters/repositories/parameter_store/contract.py
@module   Tenant parameters
@description
  What the service needs from the store of parameter values and requests.
  In plain words: values in force, requests with their state, one conditional decision, lists and the history; nothing is deleted.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT05-001 to US-PLT05-009
@subtask  ST-PLT05-001-BE-03
@contract C-PLT05-01 to C-PLT05-07
@owasp   A01 A03 A04 A09 AC-SEC-PLT05-001
"""
import uuid
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class ParameterRequest:
    """One request with who asked, who decided and when."""

    request_id: int
    tenant_id: uuid.UUID
    tenant_name: str | None
    key: str
    old_value: int
    new_value: int
    reason: str
    state: str
    origin: str
    requested_by: str
    requested_by_name: str | None
    requested_at: datetime
    decided_by: str | None
    decided_by_name: str | None
    decided_at: datetime | None
    decision_note: str | None


class ParameterStoreRepository(ABC):
    """
    @class ParameterStoreRepository
    @story US-PLT05-001 to US-PLT05-009
    @subtask ST-PLT05-001-BE-03
    In plain words: a tenant session sees only its own rows (row-level security is the second lock); `decide` changes a waiting request once and says whether it did.
    @dependencies none
    Class RTM: US-PLT05-001 | ST-PLT05-001-BE-03 | C-PLT05-01 | A01
    """

    @abstractmethod
    async def tenant_name(self, tenant_id: uuid.UUID) -> str | None:
        """The name of a tenant, or None when there is no such tenant."""

    @abstractmethod
    async def values(self, tenant_id: uuid.UUID) -> dict[str, int]:
        """The values in force of one tenant (a key with no row is not in the answer)."""

    @abstractmethod
    async def put_value(self, tenant_id: uuid.UUID, key: str, value: int, request_id: int, set_by: str) -> None:
        """Set the value in force (insert the first time)."""

    @abstractmethod
    async def add_request(self, tenant_id: uuid.UUID, key: str, old: int, new: int, reason: str, origin: str, requested_by: str, state: str = "waiting", decided_by: str | None = None) -> int | None:
        """Add a request; None when one is already waiting for this tenant and key. A request added as `approved` is decided at once (origin `platform`)."""

    @abstractmethod
    async def get_request(self, request_id: int) -> ParameterRequest | None:
        """One request, or None."""

    @abstractmethod
    async def decide(self, request_id: int, to_state: str, decided_by: str | None, note: str | None) -> bool:
        """Move a request from waiting to `to_state`; False when it was not waiting."""

    @abstractmethod
    async def unseen(self, tenant_id: uuid.UUID, requested_by: str) -> list[int]:
        """The ids of the tenant's own requests of this person that were decided (approved, rejected or expired) and not yet dismissed, newest first."""

    @abstractmethod
    async def mark_seen(self, tenant_id: uuid.UUID, request_id: int, requested_by: str) -> bool:
        """Dismisses the notice of one decided request of this person; False when it is not theirs, not decided or already dismissed."""

    @abstractmethod
    async def requests(self, tenant_id: uuid.UUID | None, state: str | None, before: int | None, limit: int) -> list[ParameterRequest]:
        """Requests newest id first (all tenants when `tenant_id` is None), optionally of one state."""

    @abstractmethod
    async def history(self, tenant_id: uuid.UUID | None, key: str | None, start: datetime, end: datetime, before: int | None, limit: int) -> list[ParameterRequest]:
        """Requests asked in the period, newest first."""

    @abstractmethod
    async def expire_before(self, cutoff: datetime) -> list[tuple[int, uuid.UUID, str]]:
        """Mark every request waiting since before `cutoff` as expired; the ids, tenants and keys changed."""
