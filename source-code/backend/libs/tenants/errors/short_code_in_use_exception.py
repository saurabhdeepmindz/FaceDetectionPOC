"""
@file     libs/tenants/errors/short_code_in_use_exception.py
@module   Tenant administration
@description
  ShortCodeInUseException.
  In plain words: the short code is taken (in any letter case, by any tenant, offboarded ones included); the answer names the other tenant to the platform administrator.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/libs/tenants/errors/short_code_in_use_exception.py
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-08
@contract C-PLT01-02
"""
from libs.common import BaseApiException


class ShortCodeInUseException(BaseApiException):
    """
    @class ShortCodeInUseException
    @story US-PLT01-002
    @subtask ST-PLT01-002-BE-08
    @contract C-PLT01-02
    In plain words: reason code SHORT_CODE_IN_USE, HTTP 409. `other_name` is the company that holds the code; only the platform pages see this answer.
    @dependencies BaseApiException
    Class RTM: US-PLT01-002 | ST-PLT01-002-BE-08 | C-PLT01-02
    """

    code = "SHORT_CODE_IN_USE"
    http_status = 409
    message = "This short code is already used by another company."

    def __init__(self, other_name: str = "") -> None:
        super().__init__(f"Used by {other_name}." if other_name else None)
        self.other_name = other_name
