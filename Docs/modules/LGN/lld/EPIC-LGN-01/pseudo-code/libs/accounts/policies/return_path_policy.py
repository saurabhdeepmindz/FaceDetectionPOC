"""
@file     libs/accounts/policies/return_path_policy.py
@module   Access control
@description
  Administrator's six-digit code is checked and the session is issued (step 2).
  In plain words: Administrator's six-digit code is checked and the session is issued (step 2). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/policies/return_path_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-06
@contract C-LGN01-02
"""

class ReturnPathPolicy:
    """
    @class ReturnPathPolicy
    @story US-LGN01-002
    @subtask ST-LGN01-002-BE-06
    @contract C-LGN01-02
    @owasp A01 AC-SEC-LGN-01-12
    In plain words: Administrator's six-digit code is checked and the session is issued (step 2).
    @dependencies none
    Class RTM: US-LGN01-002 | ST-LGN01-002-BE-06 | C-LGN01-02 | A01 AC-SEC-LGN-01-12
    """

    def choose_redirect(self):
        """
        @method ReturnPathPolicy.choose_redirect
        @story US-LGN01-002
        """
        # TODO: The page to return to is used only if it is a console page the role may open; otherwise the landing page of the role
        raise NotImplementedError

    def is_console_path(self):
        """
        @method ReturnPathPolicy.is_console_path
        @story US-LGN01-002
        """
        # TODO: The page to return to is used only if it is a console page the role may open; otherwise the landing page of the role
        raise NotImplementedError

