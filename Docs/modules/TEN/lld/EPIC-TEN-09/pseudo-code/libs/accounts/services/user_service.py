"""
@file     libs/accounts/services/user_service.py
@module   Access control
@description
  List the users of the tenant.
  In plain words: List the users of the tenant. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-09
@lld-file docs/modules/TEN/lld/EPIC-TEN-09/LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-09/pseudo-code/libs/accounts/services/user_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN09-001
@subtask  ST-TEN09-001-BE-06
@contract C-TEN09-01
"""

class UserService:
    """
    @class UserService
    @story US-TEN09-001
    @subtask ST-TEN09-001-BE-06
    @contract C-TEN09-01
    In plain words: List the users of the tenant.
    @dependencies AdminUserRepository.list_by_tenant, InvitationRepository.pending_for_users, MfaFactorRepository.active_factor_user_ids, SecondFactorStatePolicy.state_of
    Class RTM: US-TEN09-001 | ST-TEN09-001-BE-06 | C-TEN09-01
    """

    def list_users(self):
        """
        @method UserService.list_users
        @story US-TEN09-001
        """
        # TODO: step 1: Read the users of the tenant page by page. (uses `AdminUserRepository.list_by_tenant`)
        # TODO: step 2: Read which of them have an active second factor. (uses `MfaFactorRepository.active_factor_user_ids`)
        # TODO: step 3: Read the pending invitation of each (status, end date). (uses `InvitationRepository.pending_for_users`)
        # TODO: step 4: State: pending when a pending invitation exists; registered when an active factor exists; otherwise not registered yet (Suggested; Appendix B point 6). (uses `SecondFactorStatePolicy.state_of`)
        raise NotImplementedError

