"""
@file     libs/accounts/ports/mail_sender_port.py
@module   Error handling
@description
  Invitation and reset e-mails go only to the address on the account.
  In plain words: Invitation and reset e-mails go only to the address on the account. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/ports/mail_sender_port.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-012
@subtask  ST-LGN01-012-BE-02
"""

class MailSenderPort:
    """
    @class MailSenderPort
    @story US-LGN01-012
    @subtask ST-LGN01-012-BE-02
    In plain words: Invitation and reset e-mails go only to the address on the account.
    @dependencies none
    Class RTM: US-LGN01-012 | ST-LGN01-012-BE-02 | no contract
    """

    def send(self):
        """
        @method MailSenderPort.send
        @story US-LGN01-012
        """
        # TODO: steps of MailSenderPort.send as the LLD slice describes them
        raise NotImplementedError

