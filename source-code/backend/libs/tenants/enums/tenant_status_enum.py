"""
@file     libs/tenants/enums/tenant_status_enum.py
@module   Tenant administration
@description
  TenantStatus and DeliveryType.
  In plain words: the three states of a tenant and the two ways it is delivered; the text values are the ones stored in the table.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/libs/tenants/enums/tenant_status_enum.py
@lld-synced v0.1
@status   built
@story    US-PLT01-001
@subtask  ST-PLT01-001-BE-09
@contract C-PLT01-01
"""
from enum import StrEnum


class TenantStatus(StrEnum):
    """
    @class TenantStatus
    @story US-PLT01-001
    @subtask ST-PLT01-001-BE-09
    @contract C-PLT01-01
    In plain words: active, suspended or offboarded (offboarded is final; `TenantStatusPolicy` keeps the allowed steps).
    @dependencies none
    Class RTM: US-PLT01-001 | ST-PLT01-001-BE-09 | C-PLT01-01
    """

    ACTIVE = "active"
    SUSPENDED = "suspended"
    OFFBOARDED = "offboarded"


class DeliveryType(StrEnum):
    """
    @class DeliveryType
    @story US-PLT01-001
    @subtask ST-PLT01-001-BE-09
    @contract C-PLT01-01
    In plain words: cloud-hosted (has a region) or on-premise (has none).
    @dependencies none
    Class RTM: US-PLT01-001 | ST-PLT01-001-BE-09 | C-PLT01-01
    """

    CLOUD_HOSTED = "cloud_hosted"
    ON_PREMISE = "on_premise"
