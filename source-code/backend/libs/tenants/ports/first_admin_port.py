"""
@file     libs/tenants/ports/first_admin_port.py
@module   Tenant administration
@description
  FirstAdminPort.
  In plain words: what the tenant code asks of the account side: make the first administrator, issue or cancel an invitation, and read its state; the link never leaves this port as anything but a one-time value.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/libs/tenants/ports/first_admin_port.py
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-06
@contract C-PLT01-02
"""
import uuid
from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class FirstAdminRef:
    """The first administrator of a tenant: the account id and the address the invitation goes to."""

    user_id: uuid.UUID
    email: str


class FirstAdminPort(ABC):
    """
    @class FirstAdminPort
    @story US-PLT01-002
    @subtask ST-PLT01-002-BE-06
    @contract C-PLT01-02
    In plain words: `tenants` and `accounts` are peers, so the first administrator is made through this port and the adapter sits in the app.
    The administrator has no password (state invited); `issue_invitation` returns the one-time link value once, for the mail only.
    @dependencies none
    Class RTM: US-PLT01-002 | ST-PLT01-002-BE-06 | C-PLT01-02
    """

    @abstractmethod
    async def create_first_admin(self, tenant_id: uuid.UUID, name: str, email: str) -> uuid.UUID:
        """Creates the tenant administrator (state invited, no password) and returns its id; an e-mail already in use raises ConflictException."""

    @abstractmethod
    async def issue_invitation(self, user_id: uuid.UUID) -> str:
        """Issues a new invitation (it cancels the older one) and returns its one-time value."""

    @abstractmethod
    async def cancel_open_invitations(self, user_id: uuid.UUID) -> int:
        """Cancels every open invitation of the account; returns how many."""

    @abstractmethod
    async def find_first_admin(self, tenant_id: uuid.UUID) -> FirstAdminRef | None:
        """The first administrator of the tenant, or None when the tenant has none."""

    @abstractmethod
    async def invitation_state(self, tenant_id: uuid.UUID, user_id: uuid.UUID) -> str | None:
        """`pending` (not accepted yet), `accepted`, or None when the account is not the invited administrator of this tenant."""
