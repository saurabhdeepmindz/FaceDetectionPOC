"""
@file     libs/accounts/errors/last_super_admin_exception.py
@module   Accounts
@description
  Refusal for the removal of the last active Super Administrator.
  In plain words: 409 LAST_TENANT_ADMIN with one fixed message that tells what to do first.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-04
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT04-017
@subtask  ST-PLT04-017-BE-01
@contract C-PLT04-06
"""
from libs.common import BaseApiException


class LastTenantAdminException(BaseApiException):
    """
    @class LastTenantAdminException
    @story US-PLT04-017
    @subtask ST-PLT04-017-BE-01
    @contract C-PLT04-06
    In plain words: 409 LAST_TENANT_ADMIN; a tenant keeps at least one active Administrator.
    @dependencies BaseApiException
    Class RTM: US-PLT04-017 | ST-PLT04-017-BE-01 | C-PLT04-06
    """

    code = "LAST_TENANT_ADMIN"
    http_status = 409
    message = "This change is not allowed. Invite another Administrator for this tenant first."
