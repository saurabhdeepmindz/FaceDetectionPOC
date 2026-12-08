"""
@file     libs/tenants/models/new_tenant_model.py
@module   Tenant administration
@description
  NewTenant and OnboardingResult.
  In plain words: the checked input of a creation and what comes back from it.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-03
@contract C-PLT01-02
"""
from dataclasses import dataclass

from libs.tenants.enums.tenant_status_enum import DeliveryType
from libs.tenants.models.tenant_model import TenantModel


@dataclass(frozen=True)
class NewTenant:
    """The values of a creation after the schema has checked them."""

    name: str
    short_code: str
    primary_contact: str
    delivery_type: DeliveryType
    region: str | None
    requests_per_minute: int
    monthly_allowance: int
    admin_name: str
    admin_email: str


@dataclass(frozen=True)
class OnboardingResult:
    """The saved tenant, its starting limits, the first administrator (name and address) and whether the invitation was sent."""

    tenant: TenantModel
    limits: dict[str, int]
    first_admin: dict[str, str]
    invitation_sent: bool
