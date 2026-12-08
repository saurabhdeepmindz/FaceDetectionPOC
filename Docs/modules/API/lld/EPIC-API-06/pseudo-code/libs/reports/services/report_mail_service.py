"""
@file     libs/reports/services/report_mail_service.py
@module   Front-end shared pieces
@description
  Schedule a report for named users.
  In plain words: Schedule a report for named users. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/libs/reports/services/report_mail_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-009
@subtask  ST-API06-009-BE-07
@contract C-API06-09
"""

class ReportMailService:
    """
    @class ReportMailService
    @story US-API06-009
    @subtask ST-API06-009-BE-07
    @contract C-API06-09
    @owasp A10 AC-SEC-API-06-17
    In plain words: Schedule a report for named users.
    @dependencies EmailSenderPort.send, OutsideCallService.call
    Class RTM: US-API06-009 | ST-API06-009-BE-07 | C-API06-09 | A10 AC-SEC-API-06-17
    """

    def send_link(self):
        """
        @method ReportMailService.send_link
        @story US-API06-009
        """
        # TODO: step 1: Control (A10, AC-SEC-API-06-17): build the mail with a link to the console report page (the recipient must sign in; the signed storage link is never mailed) and send through `EmailSenderPort.send` (the shared adapter over `OutsideCallService`: timeout, growing retry, breaker). (uses `EmailSenderPort.send`, `OutsideCallService.call`)
        # TODO: step 2: On failure record the failure with the schedule and request id; return no internal detail. (uses `EmailSenderPort.send`, `OutsideCallService.call`)
        raise NotImplementedError

