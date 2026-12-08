"""
@file     libs/bulk_upload/errors/upload_job_not_found_exception.py
@module   Bulk upload
@description
  The refusal for a job that is not in the tenant.
  In plain words: 404 UPLOAD_JOB_NOT_FOUND; another tenant's job and an unknown one look the same.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN03-004
@subtask  ST-TEN03-003-BE-02
@contract C-TEN03-03
@owasp   A01 A03 A04 AC-SEC-TEN-10-02
"""
from libs.common import BaseApiException


class UploadJobNotFoundException(BaseApiException):
    """
    @class UploadJobNotFoundException
    @story US-TEN03-004
    @subtask ST-TEN03-003-BE-02
    @contract C-TEN03-04
    In plain words: 404 UPLOAD_JOB_NOT_FOUND.
    @dependencies BaseApiException
    Class RTM: US-TEN03-004 | ST-TEN03-003-BE-02 | C-TEN03-04
    """

    code = "UPLOAD_JOB_NOT_FOUND"
    http_status = 404
    message = "That upload was not found."
