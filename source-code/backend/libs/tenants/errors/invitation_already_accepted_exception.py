"""
@file     libs/tenants/errors/invitation_already_accepted_exception.py
@module   Tenant administration
@description
  InvitationAlreadyAcceptedException.
  In plain words: a resend after the first administrator has set the password is refused, 409 ALREADY_ACCEPTED.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/libs/tenants/errors/invitation_already_accepted_exception.py
@lld-synced v0.1
@status   built
@story    US-PLT01-003
@subtask  ST-PLT01-003-BE-03
@contract C-PLT01-06
"""
from libs.common import BaseApiException


class InvitationAlreadyAcceptedException(BaseApiException):
    """
    @class InvitationAlreadyAcceptedException
    @story US-PLT01-003
    @subtask ST-PLT01-003-BE-03
    @contract C-PLT01-06
    In plain words: code ALREADY_ACCEPTED (suggested), HTTP 409; one fixed sentence, nothing about the account.
    @dependencies BaseApiException
    Class RTM: US-PLT01-003 | ST-PLT01-003-BE-03 | C-PLT01-06
    """

    code = "ALREADY_ACCEPTED"
    http_status = 409
    message = "The first administrator has already accepted the invitation."
