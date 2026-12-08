"""
@file     libs/accounts/repositories/reset_request/contract.py
@module   Configuration and delivery
@description
  Person asks for an administrator-approved reset of the password or the app.
  In plain words: Person asks for an administrator-approved reset of the password or the app. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/repositories/reset_request/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-010
@subtask  ST-LGN01-010-BE-04
@contract C-LGN01-10, C-LGN01-11
"""

class ResetRequestRepository:
    """
    @class ResetRequestRepository
    @story US-LGN01-010
    @subtask ST-LGN01-010-BE-04
    @contract C-LGN01-10, C-LGN01-11
    In plain words: Person asks for an administrator-approved reset of the password or the app.
    @dependencies none
    Class RTM: US-LGN01-010 | ST-LGN01-010-BE-04 | C-LGN01-10, C-LGN01-11
    """

    def insert(self):
        """
        @method ResetRequestRepository.insert
        @story US-LGN01-010
        """
        # TODO: steps of ResetRequestRepository.insert as the LLD slice describes them
        raise NotImplementedError

    def cancel_open_for_user(self):
        """
        @method ResetRequestRepository.cancel_open_for_user
        @story US-LGN01-010
        """
        # TODO: steps of ResetRequestRepository.cancel_open_for_user as the LLD slice describes them
        raise NotImplementedError

    def get_in_scope(self):
        """
        @method ResetRequestRepository.get_in_scope
        @story US-LGN01-010
        """
        # TODO: steps of ResetRequestRepository.get_in_scope as the LLD slice describes them
        raise NotImplementedError

    def mark_approved(self):
        """
        @method ResetRequestRepository.mark_approved
        @story US-LGN01-010
        """
        # TODO: steps of ResetRequestRepository.mark_approved as the LLD slice describes them
        raise NotImplementedError

    def list_open_for_approver(self):
        """
        @method ResetRequestRepository.list_open_for_approver
        @story US-LGN01-010
        """
        # TODO: steps of ResetRequestRepository.list_open_for_approver as the LLD slice describes them
        raise NotImplementedError

