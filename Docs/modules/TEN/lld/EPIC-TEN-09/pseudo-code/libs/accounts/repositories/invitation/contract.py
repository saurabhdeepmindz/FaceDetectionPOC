"""
@file     libs/accounts/repositories/invitation/contract.py
@module   Input handling
@description
  Invite a colleague with a role.
  In plain words: Invite a colleague with a role. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-09
@lld-file docs/modules/TEN/lld/EPIC-TEN-09/LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-09/pseudo-code/libs/accounts/repositories/invitation/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN09-002
@subtask  ST-TEN09-002-BE-11
@contract C-TEN09-02
"""

class InvitationRepository:
    """
    @class InvitationRepository
    @story US-TEN09-002
    @subtask ST-TEN09-002-BE-11
    @contract C-TEN09-02
    In plain words: Invite a colleague with a role.
    @dependencies none
    Class RTM: US-TEN09-002 | ST-TEN09-002-BE-11 | C-TEN09-02
    """

    def add(self):
        """
        @method InvitationRepository.add
        @story US-TEN09-002
        """
        # TODO: steps of InvitationRepository.add as the LLD slice describes them
        raise NotImplementedError

    def get_pending_for_user(self):
        """
        @method InvitationRepository.get_pending_for_user
        @story US-TEN09-002
        """
        # TODO: steps of InvitationRepository.get_pending_for_user as the LLD slice describes them
        raise NotImplementedError

    def pending_for_users(self):
        """
        @method InvitationRepository.pending_for_users
        @story US-TEN09-002
        """
        # TODO: steps of InvitationRepository.pending_for_users as the LLD slice describes them
        raise NotImplementedError

    def mark(self):
        """
        @method InvitationRepository.mark
        @story US-TEN09-002
        """
        # TODO: steps of InvitationRepository.mark as the LLD slice describes them
        raise NotImplementedError

    def find_by_hash(self):
        """
        @method InvitationRepository.find_by_hash
        @story US-TEN09-002
        """
        # TODO: steps of InvitationRepository.find_by_hash as the LLD slice describes them
        raise NotImplementedError

