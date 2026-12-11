"""
@file     libs/telemetry/errors/report_job_not_found_exception.py
@module   Reports
@description
  404 REPORT_NOT_FOUND.
  In plain words: a report job, a schedule or a download link that is not there, not the tenant's, or has expired: one answer for all, so nothing is learnt about other tenants.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.2.md
@pseudo-source none (R120)
@lld-synced v0.2
@status   built
@story    US-API06-013
@subtask  ST-API06-013-BE-03
@owasp    A01 A02 A03 A04 A09
"""
from libs.common import BaseApiException


class ReportJobNotFoundException(BaseApiException):
    """
    @class ReportJobNotFoundException
    @story US-API06-013
    @subtask ST-API06-013-BE-03
    In plain words: 404 REPORT_NOT_FOUND.
    @dependencies BaseApiException
    Class RTM: US-API06-013 | ST-API06-013-BE-03 | C-API06-02
    """

    code = "REPORT_NOT_FOUND"
    http_status = 404
    message = "That report was not found, or it has expired."
