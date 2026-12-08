"""
@file     libs/accounts/policies/invitation_status_policy.py
@module   Input handling
@description
  InvitationStatusPolicy can_move(from_status, to_status) (pending to used, cancelled, replaced, expired) [security].
  In plain words: InvitationStatusPolicy can_move(from_status, to_status) (pending to used, cancelled, replaced, expired) [security]. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-09
@lld-file docs/modules/TEN/lld/EPIC-TEN-09/LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-09/pseudo-code/libs/accounts/policies/invitation_status_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN09-002
@subtask  ST-TEN09-002-BE-09
@contract C-TEN09-02
"""

class InvitationStatusPolicy:
    """
    @class InvitationStatusPolicy
    @story US-TEN09-002
    @subtask ST-TEN09-002-BE-09
    @contract C-TEN09-02
    In plain words: InvitationStatusPolicy can_move(from_status, to_status) (pending to used, cancelled, replaced, expired) [security].
    @dependencies none
    Class RTM: US-TEN09-002 | ST-TEN09-002-BE-09 | C-TEN09-02
    """

    def run(self):
        """
        @method InvitationStatusPolicy.run
        @story US-TEN09-002
        """
        # TODO: steps of InvitationStatusPolicy.run as the LLD slice describes them
        raise NotImplementedError

