"""
@file     libs/audit/repositories/check_log/contract.py
@module   Access control
@description
  Record one row per check in a log nobody can change.
  In plain words: Record one row per check in a log nobody can change. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-07
@lld-file docs/modules/TEN/lld/EPIC-TEN-07/LLD-EPIC-TEN-07-audit-log-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-07/pseudo-code/libs/audit/repositories/check_log/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN07-001
@subtask  ST-TEN07-001-BE-04
@contract C-TEN07-05
"""

class CheckLogRepository:
    """
    @class CheckLogRepository
    @story US-TEN07-001
    @subtask ST-TEN07-001-BE-04
    @contract C-TEN07-05
    @owasp A08 AC-SEC-TEN-14-14
    In plain words: Record one row per check in a log nobody can change.
    @dependencies none
    Class RTM: US-TEN07-001 | ST-TEN07-001-BE-04 | C-TEN07-05 | A08 AC-SEC-TEN-14-14
    """

    def add(self):
        """
        @method CheckLogRepository.add
        @story US-TEN07-001
        """
        # TODO: Application role has INSERT and SELECT only; no update or delete method exists
        raise NotImplementedError

    def page(self):
        """
        @method CheckLogRepository.page
        @story US-TEN07-001
        """
        # TODO: Application role has INSERT and SELECT only; no update or delete method exists
        raise NotImplementedError

    def get_one(self):
        """
        @method CheckLogRepository.get_one
        @story US-TEN07-001
        """
        # TODO: Application role has INSERT and SELECT only; no update or delete method exists
        raise NotImplementedError

    def stream(self):
        """
        @method CheckLogRepository.stream
        @story US-TEN07-001
        """
        # TODO: Application role has INSERT and SELECT only; no update or delete method exists
        raise NotImplementedError

