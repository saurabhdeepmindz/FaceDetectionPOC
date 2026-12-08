"""
@file     libs/accounts/services/password_service.py
@module   Session and credentials
@description
  (same answer always).
  In plain words: (same answer always). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/services/password_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-014, US-SEC01-016
@subtask  ST-SEC01-014-BE-08
"""

class PasswordService:
    """
    @class PasswordService
    @story US-SEC01-014, US-SEC01-016
    @subtask ST-SEC01-014-BE-08
    In plain words: (same answer always).
    @dependencies InvitationLinkService.issue
    Class RTM: US-SEC01-014, US-SEC01-016 | ST-SEC01-014-BE-08 | no contract
    """

    def set_password(self, user, new_password, link):
        """
        @method PasswordService.set_password
        @story US-SEC01-014, US-SEC01-016
        """
        # TODO: steps of PasswordService.set_password as the LLD slice describes them
        raise NotImplementedError

    def request_reset(self, username):
        """
        @method PasswordService.request_reset
        @story US-SEC01-014, US-SEC01-016
        """
        # TODO: step 1: Answer is always the same, whether the account exists or not; a link is issued only when it exists (uses `InvitationLinkService.issue`)
        raise NotImplementedError

    def change_password(self, user, old, new):
        """
        @method PasswordService.change_password
        @story US-SEC01-014, US-SEC01-016
        """
        # TODO: steps of PasswordService.change_password as the LLD slice describes them
        raise NotImplementedError

