"""
@file     libs/accounts/utils/mail_header_util.py
@module   Error handling
@description
  Invitation and reset e-mails go only to the address on the account.
  In plain words: Invitation and reset e-mails go only to the address on the account. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/utils/mail_header_util.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-012
@subtask  ST-LGN01-012-BE-05
"""

class MailHeaderUtil:
    """
    @class MailHeaderUtil
    @story US-LGN01-012
    @subtask ST-LGN01-012-BE-05
    @owasp A10 AC-SEC-LGN-01-15
    In plain words: Invitation and reset e-mails go only to the address on the account.
    @dependencies none
    Class RTM: US-LGN01-012 | ST-LGN01-012-BE-05 | no contract | A10 AC-SEC-LGN-01-15
    """

    def strip_line_breaks(self):
        """
        @method MailHeaderUtil.strip_line_breaks
        @story US-LGN01-012
        """
        # TODO: Line breaks are removed from every value placed in a mail header or subject
        raise NotImplementedError

