"""
@file     libs/accounts/services/platform_user_query_service.py
@module   Access control
@description
  Super Administrator: list platform administrators with role, second factor and state.
  In plain words: Super Administrator: list platform administrators with role, second factor and state. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-04
@lld-file docs/modules/PLT/lld/EPIC-PLT-04/LLD-EPIC-PLT-04-platform-administrators-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-04/pseudo-code/libs/accounts/services/platform_user_query_service.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT04-001
@subtask  ST-PLT04-001-BE-09
@contract C-PLT04-01
"""

class PlatformUserQueryService:
    """
    @class PlatformUserQueryService
    @story US-PLT04-001
    @subtask ST-PLT04-001-BE-09
    @contract C-PLT04-01
    In plain words: Super Administrator: list platform administrators with role, second factor and state.
    @dependencies none
    Class RTM: US-PLT04-001 | ST-PLT04-001-BE-09 | C-PLT04-01
    """

    def list_users(self):
        """
        @method PlatformUserQueryService.list_users
        @story US-PLT04-001
        """
        # TODO: step 1: Guard: platform role; Support may read; tenant credentials refused and audited (uses Reuse PlatformRoleDependency (EPIC-SEC-01))
        # TODO: step 2: Read platform users (tenant empty) in pages of limit, cursor (uses DatabaseUserRepository.list_platform)
        # TODO: step 3: Work out each state: Locked from the lock rule, Invite pending, Active; second factor flag (uses PlatformUserQueryService._state_of)
        # TODO: step 4: Mark the caller row is_self (uses PlatformUserQueryService.list_users)
        # TODO: step 5: Shape: name, e-mail, role, states, invitation dates only (uses PlatformUserPresenter.present_list)
        raise NotImplementedError

    def _state_of(self):
        """
        @method PlatformUserQueryService._state_of
        @story US-PLT04-001
        """
        # TODO: steps of PlatformUserQueryService._state_of as the LLD slice describes them
        raise NotImplementedError

