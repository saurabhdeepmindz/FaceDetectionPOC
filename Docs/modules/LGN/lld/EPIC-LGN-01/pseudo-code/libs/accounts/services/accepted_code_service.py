"""
@file     libs/accounts/services/accepted_code_service.py
@module   Access control
@description
  Administrator's six-digit code is checked and the session is issued (step 2).
  In plain words: Administrator's six-digit code is checked and the session is issued (step 2). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/accepted_code_service.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-04
@contract C-LGN01-02
"""

class AcceptedCodeService:
    """
    @class AcceptedCodeService
    @story US-LGN01-002
    @subtask ST-LGN01-002-BE-04
    @contract C-LGN01-02
    @owasp A07 AC-SEC-LGN-01-05
    In plain words: Administrator's six-digit code is checked and the session is issued (step 2).
    @dependencies none
    Class RTM: US-LGN01-002 | ST-LGN01-002-BE-04 | C-LGN01-02 | A07 AC-SEC-LGN-01-05
    """

    def was_used(self):
        """
        @method AcceptedCodeService.was_used
        @story US-LGN01-002
        """
        # TODO: A code already accepted once is refused again within its time window
        raise NotImplementedError

    def remember(self):
        """
        @method AcceptedCodeService.remember
        @story US-LGN01-002
        """
        # TODO: A code already accepted once is refused again within its time window
        raise NotImplementedError

