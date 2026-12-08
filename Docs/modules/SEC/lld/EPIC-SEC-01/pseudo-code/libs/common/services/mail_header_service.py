"""
@file     libs/common/services/mail_header_service.py
@module   Input handling
@description
  returns safe header values; refuses an address with a line break or a second recipient.
  In plain words: returns safe header values; refuses an address with a line break or a second recipient. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/mail_header_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-006
@subtask  ST-SEC01-006-BE-03
"""

class MailHeaderService:
    """
    @class MailHeaderService
    @story US-SEC01-006
    @subtask ST-SEC01-006-BE-03
    In plain words: returns safe header values; refuses an address with a line break or a second recipient.
    @dependencies none
    Class RTM: US-SEC01-006 | ST-SEC01-006-BE-03 | no contract
    """

    def build(self, to, subject):
        """
        @method MailHeaderService.build
        @story US-SEC01-006
        """
        # TODO: steps of MailHeaderService.build as the LLD slice describes them
        raise NotImplementedError

