"""
@file     libs/tenants/errors/tenant_suspended_exception.py
@module   Device API: enrolment
@description
  Raised when the tenant of a key is not active.
  In plain words: reason code TENANT_SUSPENDED, HTTP 403; nothing is stored.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/tenants/errors/tenant_suspended_exception.py
@lld-synced v0.1
@status   built
@story    US-API01-007
@subtask  ST-API01-007-BE-07
@owasp   A01 AC-SEC-API-01-03
"""
from libs.common import BaseApiException


class TenantSuspendedException(BaseApiException):
    """
    @class TenantSuspendedException
    @story US-API01-007
    @subtask ST-API01-007-BE-07
    In plain words: reason code TENANT_SUSPENDED, HTTP 403; the same reply for a suspended and an offboarded tenant.
    @dependencies BaseApiException
    Class RTM: US-API01-007 | ST-API01-007-BE-07 | no contract
    """

    code = "TENANT_SUSPENDED"
    http_status = 403
    message = "Access for this company is suspended. Contact the administrator."
