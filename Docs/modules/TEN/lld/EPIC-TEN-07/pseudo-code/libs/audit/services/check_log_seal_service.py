"""
@file     libs/audit/services/check_log_seal_service.py
@module   Access control
@description
  Record one row per check in a log nobody can change.
  In plain words: Record one row per check in a log nobody can change. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-07
@lld-file docs/modules/TEN/lld/EPIC-TEN-07/LLD-EPIC-TEN-07-audit-log-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-07/pseudo-code/libs/audit/services/check_log_seal_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN07-001
@subtask  ST-TEN07-001-BE-08
@contract C-TEN07-05
"""

class CheckLogSealService:
    """
    @class CheckLogSealService
    @story US-TEN07-001
    @subtask ST-TEN07-001-BE-08
    @contract C-TEN07-05
    @owasp A08 AC-SEC-TEN-14-14
    In plain words: Record one row per check in a log nobody can change.
    @dependencies none
    Class RTM: US-TEN07-001 | ST-TEN07-001-BE-08 | C-TEN07-05 | A08 AC-SEC-TEN-14-14
    """

    def row_mac(self):
        """
        @method CheckLogSealService.row_mac
        @story US-TEN07-001
        """
        # TODO: Existing entry cannot be changed or removed through the application; a change behind it is detected
        raise NotImplementedError

    def seal_day(self):
        """
        @method CheckLogSealService.seal_day
        @story US-TEN07-001
        """
        # TODO: Existing entry cannot be changed or removed through the application; a change behind it is detected
        raise NotImplementedError

    def verify_day(self):
        """
        @method CheckLogSealService.verify_day
        @story US-TEN07-001
        """
        # TODO: Existing entry cannot be changed or removed through the application; a change behind it is detected
        raise NotImplementedError

