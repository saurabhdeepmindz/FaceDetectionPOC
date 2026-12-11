"""
@file     libs/telemetry/errors/too_many_report_jobs_exception.py
@module   Reports
@description
  409 TOO_MANY_REPORTS.
  In plain words: a tenant may have 3 reports waiting or running and 5 schedules; more is refused until one finishes or is removed.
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
from libs.common import ConflictException


class TooManyReportJobsException(ConflictException):
    """
    @class TooManyReportJobsException
    @story US-API06-013
    @subtask ST-API06-013-BE-03
    In plain words: 409 TOO_MANY_REPORTS.
    @dependencies ConflictException
    Class RTM: US-API06-013 | ST-API06-013-BE-03 | C-API06-02
    """

    code = "TOO_MANY_REPORTS"
    message = "Too many reports are waiting, or too many schedules exist. Wait for one to finish or remove one."
