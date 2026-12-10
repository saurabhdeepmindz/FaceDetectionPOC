"""
@file     libs/audit/errors/check_not_found_exception.py
@module   Audit log
@description
  CheckNotFoundException.
  In plain words: HTTP 404 with one fixed sentence, the same for an unknown check and for another tenant's check.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-07
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN07-002, US-TEN07-003, US-TEN07-004
@subtask  ST-TEN07-002-BE-02
@contract C-TEN07-01, C-TEN07-02, C-TEN07-03
@owasp   A01 A03 A09 AC-SEC-TEN-14-01
"""
from libs.common import BaseApiException


class CheckNotFoundException(BaseApiException):
    """
    @class CheckNotFoundException
    @story US-TEN07-003
    @subtask ST-TEN07-003-BE-02
    @contract C-TEN07-02
    In plain words: HTTP 404, code NOT_FOUND; it cannot tell a missing check from another tenant's.
    @dependencies BaseApiException
    Class RTM: US-TEN07-003 | ST-TEN07-003-BE-02 | C-TEN07-02 | A01
    """

    code = "NOT_FOUND"
    http_status = 404
    message = "The resource was not found."
