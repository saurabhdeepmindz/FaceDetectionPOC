"""
@file     libs/accounts/errors/idle_session_exception.py
@module   Access control
@description
  IdleSessionException: 401, the session ended because nothing was done for the idle time.
  In plain words: carries the idle minutes so the page can say how long it was.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/errors/idle_session_exception.py
@lld-synced v0.1
@status   built
@story    US-LGN01-004
@subtask  ST-LGN01-004-BE-02
@contract C-LGN01-04
"""
from libs.common import UnauthorizedException


class IdleSessionException(UnauthorizedException):
    """
    @class IdleSessionException
    @story US-LGN01-004
    @subtask ST-LGN01-004-BE-02
    @contract C-LGN01-04
    @owasp A07 AC-SEC-LGN-01-09
    In plain words: a 401 whose `idle_minutes` tells the console to show the Session ended page.
    @dependencies UnauthorizedException
    Class RTM: US-LGN01-004 | ST-LGN01-004-BE-02 | C-LGN01-04 | A07 AC-SEC-LGN-01-09
    """

    def __init__(self, idle_minutes: int) -> None:
        super().__init__("session idle")
        self.idle_minutes = int(idle_minutes)
