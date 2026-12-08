"""
@file     config/mail.py
@module   Error handling
@description
  Invitation and reset e-mails go only to the address on the account.
  In plain words: Invitation and reset e-mails go only to the address on the account. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/config/mail.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-012
@subtask  ST-LGN01-012-BE-06
"""

class MailSettings:
    """
    @class MailSettings
    @story US-LGN01-012
    @subtask ST-LGN01-012-BE-06
    In plain words: Invitation and reset e-mails go only to the address on the account.
    @dependencies none
    Class RTM: US-LGN01-012 | ST-LGN01-012-BE-06 | no contract
    """

    def timeout_seconds(self):
        """
        @method MailSettings.timeout_seconds
        @story US-LGN01-012
        """
        # TODO: steps of MailSettings.timeout_seconds as the LLD slice describes them
        raise NotImplementedError

    def max_retries(self):
        """
        @method MailSettings.max_retries
        @story US-LGN01-012
        """
        # TODO: steps of MailSettings.max_retries as the LLD slice describes them
        raise NotImplementedError

    def first_wait_seconds(self):
        """
        @method MailSettings.first_wait_seconds
        @story US-LGN01-012
        """
        # TODO: steps of MailSettings.first_wait_seconds as the LLD slice describes them
        raise NotImplementedError

    def link_base_url(self):
        """
        @method MailSettings.link_base_url
        @story US-LGN01-012
        """
        # TODO: steps of MailSettings.link_base_url as the LLD slice describes them
        raise NotImplementedError

