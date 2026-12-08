"""
@file     apps/admin_api/schemas/tenants/create_tenant_schema.py
@module   Tenant administration
@description
  CreateTenantSchema.
  In plain words: the body of the create call: every field is checked for type, length, format and range and all wrong fields are named; nothing is saved here.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/apps/admin_api/schemas/tenants/create_tenant_schema.py
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-02
@contract C-PLT01-02
"""
import re

from pydantic import StrictInt, StrictStr, ValidationInfo, field_validator

from libs.common import StrictRequestModel
from libs.tenants import DeliveryType

SHORT_CODE = re.compile(r"^[A-Za-z0-9]{2,8}$")
EMAIL = re.compile(r"^[A-Za-z0-9._%+-]{1,64}@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)+$")
TEXT_MAX = 200
EMAIL_MAX = 254
REGIONS = ("ap-south-1",)  # India (Mumbai); the list is a setting of the tenant epic, a suggested value until the owner confirms
RPM_RANGE = (1, 6000)  # requests per minute per key (suggested range, a parameter for the owner)
ALLOWANCE_RANGE = (1, 100_000_000)  # checks a month (suggested range, a parameter for the owner)


class CreateTenantSchema(StrictRequestModel):
    """
    @class CreateTenantSchema
    @story US-PLT01-002
    @subtask ST-PLT01-002-BE-02
    @contract C-PLT01-02
    @owasp A03 AC-SEC-PLT-05-02
    @owasp A03 AC-SEC-PLT-05-08
    In plain words: company name, short code (2 to 8 letters or digits), primary contact, delivery type, region (needed for cloud-hosted, absent for on-premise),
    the two starting limits, and the first administrator's name and e-mail. Control characters (line breaks too) are refused by the base class; any other field is refused.
    @dependencies StrictRequestModel, DeliveryType
    Class RTM: US-PLT01-002 | ST-PLT01-002-BE-02 | C-PLT01-02 | A03 AC-SEC-PLT-05-02; A03 AC-SEC-PLT-05-08
    """

    name: StrictStr
    short_code: StrictStr
    primary_contact: StrictStr
    delivery_type: DeliveryType
    region: StrictStr | None = None
    requests_per_minute: StrictInt
    monthly_allowance: StrictInt
    admin_name: StrictStr
    admin_email: StrictStr

    @field_validator("short_code")
    @classmethod
    def validate_short_code(cls, value: str) -> str:
        """@method CreateTenantSchema.validate_short_code  2 to 8 letters or digits."""
        if not SHORT_CODE.fullmatch(value):
            raise ValueError("short code must be 2 to 8 letters or digits")
        return value

    @field_validator("region")
    @classmethod
    def validate_region_rule(cls, value: str | None, info: ValidationInfo) -> str | None:
        """@method CreateTenantSchema.validate_region_rule  Cloud-hosted needs a known region; on-premise has none."""
        delivery = info.data.get("delivery_type")
        if delivery == DeliveryType.ON_PREMISE and value is not None:
            raise ValueError("an on-premise tenant has no region")
        if delivery == DeliveryType.CLOUD_HOSTED and value not in REGIONS:
            raise ValueError("a cloud-hosted tenant needs a known region")
        return value

    @field_validator("requests_per_minute")
    @classmethod
    def validate_rpm(cls, value: int) -> int:
        """@method CreateTenantSchema.validate_limits  Requests per minute in range (a boolean is not a number here)."""
        return cls._within(value, RPM_RANGE, "requests per minute")

    @field_validator("monthly_allowance")
    @classmethod
    def validate_allowance(cls, value: int) -> int:
        """@method CreateTenantSchema.validate_limits  Monthly allowance in range."""
        return cls._within(value, ALLOWANCE_RANGE, "monthly allowance")

    @field_validator("admin_email")
    @classmethod
    def validate_admin_email(cls, value: str) -> str:
        """@method CreateTenantSchema.validate_admin_email  One plain address, at most 254 characters."""
        if len(value) > EMAIL_MAX or not EMAIL.fullmatch(value):
            raise ValueError("e-mail must be one plain address")
        return value

    @field_validator("name", "primary_contact", "admin_name")
    @classmethod
    def validate_text(cls, value: str) -> str:
        """@method CreateTenantSchema.validate_text  1 to 200 characters; kept exactly as typed (no markup is removed or run)."""
        if not 1 <= len(value) <= TEXT_MAX:
            raise ValueError("text must be 1 to 200 characters")
        return value

    @staticmethod
    def _within(value: int, bounds: tuple[int, int], label: str) -> int:
        if isinstance(value, bool) or not bounds[0] <= value <= bounds[1]:
            raise ValueError(f"{label} must be {bounds[0]} to {bounds[1]}")
        return value
