"""
@file     apps/admin_api/schemas/tenants/tenant_change_schema.py
@module   Admin API
@description
  The bodies of the status change and the limits change.
  In plain words: `StatusChangeSchema` is the new status and, for an offboard, the short code typed again; `LimitsChangeSchema` is the two whole numbers; unknown fields are refused; the range check is made once, in the service.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-004
@subtask  ST-PLT01-004-BE-02
@contract C-PLT01-04
@owasp   A04 AC-SEC-PLT-05-03
"""
from pydantic import StrictInt, StrictStr

from libs.common import StrictRequestModel


class StatusChangeSchema(StrictRequestModel):
    """
    @class StatusChangeSchema
    @story US-PLT01-004
    @subtask ST-PLT01-004-BE-02
    In plain words: `status`, the optional `confirm` (up to 16 characters) and the `reason` (checked by the service: 3 to 300 characters); nothing else is accepted.
    """

    status: StrictStr
    confirm: StrictStr | None = None
    reason: StrictStr | None = None


class LimitsChangeSchema(StrictRequestModel):
    """
    @class LimitsChangeSchema
    @story US-PLT01-004
    @subtask ST-PLT01-004-BE-02
    In plain words: two whole numbers; a number in a string or a decimal is refused.
    """

    requests_per_minute: StrictInt
    monthly_allowance: StrictInt


class KeepPeriodSchema(StrictRequestModel):
    """
    @class KeepPeriodSchema
    @story US-PLT01-014
    @subtask ST-PLT01-014-BE-02
    In plain words: one whole number of months; a string or a decimal is refused, the range is checked by the service.
    """

    keep_months: StrictInt


class DeleteTenantSchema(StrictRequestModel):
    """
    @class DeleteTenantSchema
    @story US-PLT01-016
    @subtask ST-PLT01-016-BE-02
    In plain words: the tenant short code typed again to confirm permanent deletion, plus an optional reason.
    """

    confirm: StrictStr
    reason: StrictStr | None = None
