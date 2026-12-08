"""
@file     libs/tenants/errors/tenant_not_found_exception.py
@module   Tenant administration
@description
  TenantNotFoundException.
  In plain words: the tenant, or its first administrator, is not there: 404 NOT_FOUND.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-003
@subtask  ST-PLT01-003-BE-01
@contract C-PLT01-06
"""
from libs.common import BaseApiException


class TenantNotFoundException(BaseApiException):
    """
    @class TenantNotFoundException
    @story US-PLT01-003
    @subtask ST-PLT01-003-BE-01
    @contract C-PLT01-06
    In plain words: HTTP 404, code NOT_FOUND, one fixed sentence.
    @dependencies BaseApiException
    Class RTM: US-PLT01-003 | ST-PLT01-003-BE-01 | C-PLT01-06
    """

    code = "NOT_FOUND"
    http_status = 404
    message = "The resource was not found."
