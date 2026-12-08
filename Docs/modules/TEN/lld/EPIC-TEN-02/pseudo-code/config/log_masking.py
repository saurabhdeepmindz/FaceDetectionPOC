"""
@file     config/log_masking.py
@module   Platform security
@description
  add fields q.
  In plain words: add fields q. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-02
@lld-file docs/modules/TEN/lld/EPIC-TEN-02/LLD-EPIC-TEN-02-employee-list-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-02/pseudo-code/config/log_masking.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN02-001
@subtask  ST-TEN02-001-BE-07
@contract C-TEN02-01
"""

class LogMaskingSettings:
    """
    @class LogMaskingSettings
    @story US-TEN02-001
    @subtask ST-TEN02-001-BE-07
    @contract C-TEN02-01
    @owasp A02 AC-SEC-TEN-09-04
    In plain words: add fields q.
    @dependencies none
    Class RTM: US-TEN02-001 | ST-TEN02-001-BE-07 | C-TEN02-01 | A02 AC-SEC-TEN-09-04
    """

    def full_name(self):
        """
        @method LogMaskingSettings.full_name
        @story US-TEN02-001
        """
        # TODO: Names and ids masked in log lines
        raise NotImplementedError

    def employee_id(self):
        """
        @method LogMaskingSettings.employee_id
        @story US-TEN02-001
        """
        # TODO: Names and ids masked in log lines
        raise NotImplementedError

    def reason(self):
        """
        @method LogMaskingSettings.reason
        @story US-TEN02-001
        """
        # TODO: Names and ids masked in log lines
        raise NotImplementedError

