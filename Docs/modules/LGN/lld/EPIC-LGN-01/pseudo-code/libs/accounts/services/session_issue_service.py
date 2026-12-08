"""
@file     libs/accounts/services/session_issue_service.py
@module   Access control
@description
  Administrator's six-digit code is checked and the session is issued (step 2).
  In plain words: Administrator's six-digit code is checked and the session is issued (step 2). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/session_issue_service.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-05
@contract C-LGN01-02, C-LGN01-09
"""

class SessionIssueService:
    """
    @class SessionIssueService
    @story US-LGN01-002
    @subtask ST-LGN01-002-BE-05
    @contract C-LGN01-02, C-LGN01-09
    @owasp A07 AC-SEC-LGN-01-08
    In plain words: Administrator's six-digit code is checked and the session is issued (step 2).
    @dependencies none
    Class RTM: US-LGN01-002 | ST-LGN01-002-BE-05 | C-LGN01-02, C-LGN01-09 | A07 AC-SEC-LGN-01-08
    """

    def issue_session(self):
        """
        @method SessionIssueService.issue_session
        @story US-LGN01-002
        """
        # TODO: A new session value replaces any earlier one; the cookie is HTTP-only, secure and same-site
        raise NotImplementedError

