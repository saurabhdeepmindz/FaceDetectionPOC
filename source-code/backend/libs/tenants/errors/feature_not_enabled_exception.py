"""
@file     libs/tenants/errors/feature_not_enabled_exception.py
@module   Tenant limits
@description
  FeatureNotEnabledException.
  In plain words: reason code FEATURE_NOT_ENABLED, HTTP 403.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-007
@subtask  ST-PLT02-007-BE-04
@owasp   A01 AC-SEC-PLT-06-05
"""
from libs.common import BaseApiException


class FeatureNotEnabledException(BaseApiException):
    """
    @class FeatureNotEnabledException
    @story US-PLT02-007
    @subtask ST-PLT02-007-BE-04
    @owasp A01 AC-SEC-PLT-06-05
    In plain words: the capability asked for is switched off for this tenant.
    @dependencies BaseApiException
    Class RTM: US-PLT02-007 | ST-PLT02-007-BE-04 | no contract | A01 AC-SEC-PLT-06-05
    """

    code = "FEATURE_NOT_ENABLED"
    http_status = 403
    message = "This capability is not enabled for this company."
