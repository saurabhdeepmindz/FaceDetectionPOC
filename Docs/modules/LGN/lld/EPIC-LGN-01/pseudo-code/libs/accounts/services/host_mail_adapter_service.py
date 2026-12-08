"""
@file     libs/accounts/services/host_mail_adapter_service.py
@module   Error handling
@description
  Invitation and reset e-mails go only to the address on the account.
  In plain words: Invitation and reset e-mails go only to the address on the account. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/host_mail_adapter_service.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-012
@subtask  ST-LGN01-012-BE-03
"""

class HostMailAdapter:
    """
    @class HostMailAdapter
    @story US-LGN01-012
    @subtask ST-LGN01-012-BE-03
    @owasp A10 AC-SEC-LGN-01-15
    In plain words: Invitation and reset e-mails go only to the address on the account.
    @dependencies none
    Class RTM: US-LGN01-012 | ST-LGN01-012-BE-03 | no contract | A10 AC-SEC-LGN-01-15
    """

    def send(self):
        """
        @method HostMailAdapter.send
        @story US-LGN01-012
        """
        # TODO: Invitation and reset e-mail goes only to the address held on the account, with a time limit, growing retries and a stop
        raise NotImplementedError

