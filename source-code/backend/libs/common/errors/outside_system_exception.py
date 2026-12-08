"""
@file     libs/common/errors/outside_system_exception.py
@module   Configuration and delivery
@description
  Internal failure of an outside system (never shown to a caller); carries the status the system gave.
  In plain words: what the stand-in outside system raises when it is set to fail; the outside-call wrapper
  turns it into the standard 503 and drops the inner text.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/outside_system_fakes.py
@lld-synced v0.1
@status   built
@story    US-SEC01-027
@subtask  ST-SEC01-027-BE-03
"""


class OutsideSystemException(Exception):
    """
    @class OutsideSystemException
    @story US-SEC01-027
    @subtask ST-SEC01-027-BE-03
    In plain words: an outside system answered with a failure status; the text is for the log only.
    @dependencies none
    Class RTM: US-SEC01-027 | ST-SEC01-027-BE-03 | no contract
    """

    def __init__(self, message: str, status_code: int = 503) -> None:
        super().__init__(message)
        self.status_code = status_code
