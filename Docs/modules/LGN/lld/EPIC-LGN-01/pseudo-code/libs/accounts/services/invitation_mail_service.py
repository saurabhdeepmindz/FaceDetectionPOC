"""
@file     libs/accounts/services/invitation_mail_service.py
@module   Error handling
@description
  Invitation and reset e-mails go only to the address on the account.
  In plain words: Invitation and reset e-mails go only to the address on the account. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/invitation_mail_service.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-012
@subtask  ST-LGN01-012-BE-01
@contract C-LGN01-07, C-LGN01-11
"""

class InvitationMailService:
    """
    @class InvitationMailService
    @story US-LGN01-012
    @subtask ST-LGN01-012-BE-01
    @contract C-LGN01-07, C-LGN01-11
    @owasp A05 AC-SEC-LGN-01-15
    In plain words: Invitation and reset e-mails go only to the address on the account.
    @dependencies none
    Class RTM: US-LGN01-012 | ST-LGN01-012-BE-01 | C-LGN01-07, C-LGN01-11 | A05 AC-SEC-LGN-01-15
    """

    def send_link(self):
        """
        @method InvitationMailService.send_link
        @story US-LGN01-012
        """
        # TODO: step 1: Load the address from the account record; a request never supplies it (control step for AC-SEC-LGN-01-15). (uses AdminUserRepository.get_by_id)
        # TODO: step 2: Build the message with the link and nothing else secret; strip line breaks from every header value. (uses InvitationMailService.build_message, MailHeaderUtil.strip_line_breaks)
        # TODO: step 3: Send with a timeout; retries wait longer each time and stop after the stated number. (uses MailSenderPort.send, HostMailAdapter.send, OutsideCallService.call, MailSettings.max_retries)
        # TODO: step 4: A slow or failed service gives the standard answer without internal detail; the outcome is logged without secrets. (uses ExceptionHandler.handle, AuthAuditService.record_approval)
        raise NotImplementedError

    def build_message(self):
        """
        @method InvitationMailService.build_message
        @story US-LGN01-012
        """
        # TODO: A slow or failing mail service gives the standard answer with no internal detail; no stack, query or path in a failure body
        raise NotImplementedError

