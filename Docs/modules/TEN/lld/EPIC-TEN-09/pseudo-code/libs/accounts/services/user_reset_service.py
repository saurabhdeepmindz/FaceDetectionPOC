"""
@file     libs/accounts/services/user_reset_service.py
@module   Configuration and delivery
@description
  UserResetService reset_second_factor [security].
  In plain words: UserResetService reset_second_factor [security]. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-09
@lld-file docs/modules/TEN/lld/EPIC-TEN-09/LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-09/pseudo-code/libs/accounts/services/user_reset_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN09-005
@subtask  ST-TEN09-005-BE-02
@contract C-TEN09-05
"""

class UserResetService:
    """
    @class UserResetService
    @story US-TEN09-005
    @subtask ST-TEN09-005-BE-02
    @contract C-TEN09-05
    @owasp A01 AC-SEC-TEN-16-06
    @owasp A07 AC-SEC-TEN-16-09
    In plain words: UserResetService reset_second_factor [security].
    @dependencies none
    Class RTM: US-TEN09-005 | ST-TEN09-005-BE-02 | C-TEN09-05 | A01 AC-SEC-TEN-16-06; A07 AC-SEC-TEN-16-09
    """

    def run(self):
        """
        @method UserResetService.run
        @story US-TEN09-005
        """
        # TODO: Only an Administrator of the same tenant can approve a second-factor reset
        raise NotImplementedError

