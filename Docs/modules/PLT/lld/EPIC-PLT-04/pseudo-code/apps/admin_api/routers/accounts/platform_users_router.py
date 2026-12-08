"""
@file     apps/admin_api/routers/accounts/platform_users_router.py
@module   Access control
@description
  .add_user; .resend_invitation; .unlock_user; .change_role; .remove_user.
  In plain words: .add_user; .resend_invitation; .unlock_user; .change_role; .remove_user. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-04
@lld-file docs/modules/PLT/lld/EPIC-PLT-04/LLD-EPIC-PLT-04-platform-administrators-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-04/pseudo-code/apps/admin_api/routers/accounts/platform_users_router.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT04-001
@subtask  ST-PLT04-001-BE-11
@contract C-PLT04-01
"""

class platform_users_router:
    """
    @class platform_users_router
    @story US-PLT04-001
    @subtask ST-PLT04-001-BE-11
    @contract C-PLT04-01
    @owasp A01 AC-SEC-PLT-08-01
    @owasp A09 AC-SEC-PLT-08-01
    In plain words: .add_user; .resend_invitation; .unlock_user; .change_role; .remove_user.
    @dependencies none
    Class RTM: US-PLT04-001 | ST-PLT04-001-BE-11 | C-PLT04-01 | A01 AC-SEC-PLT-08-01; A09 AC-SEC-PLT-08-01
    """

    def list_users(self):
        """
        @method platform_users_router.list_users
        @story US-PLT04-001
        """
        # TODO: step 1: Guard: platform role; Support may read; tenant credentials refused and audited (uses Reuse PlatformRoleDependency (EPIC-SEC-01))
        # TODO: step 2: Read platform users (tenant empty) in pages of limit, cursor (uses DatabaseUserRepository.list_platform)
        # TODO: step 3: Work out each state: Locked from the lock rule, Invite pending, Active; second factor flag (uses PlatformUserQueryService._state_of)
        # TODO: step 4: Mark the caller row is_self (uses PlatformUserQueryService.list_users)
        # TODO: step 5: Shape: name, e-mail, role, states, invitation dates only (uses PlatformUserPresenter.present_list)
        raise NotImplementedError

class platform_users_router:
    """
    @class platform_users_router
    @story US-PLT04-003
    @subtask ST-PLT04-003-BE-03
    @contract C-PLT04-03
    @owasp A01 AC-SEC-PLT-08-01
    @owasp A09 AC-SEC-PLT-08-01
    In plain words: Super Administrator: send the invitation again.
    @dependencies none
    Class RTM: US-PLT04-003 | ST-PLT04-003-BE-03 | C-PLT04-03 | A01 AC-SEC-PLT-08-01; A09 AC-SEC-PLT-08-01
    """

    def resend_invitation(self):
        """
        @method platform_users_router.resend_invitation
        @story US-PLT04-003
        """
        # TODO: Only a Super Administrator may add, resend, unlock, change role or remove; Support, tenant roles and no session are refused; tenant credentials never reach the platform routes
        raise NotImplementedError

class platform_users_router:
    """
    @class platform_users_router
    @story US-PLT04-004
    @subtask ST-PLT04-004-BE-03
    @contract C-PLT04-04
    @owasp A01 AC-SEC-PLT-08-01
    @owasp A09 AC-SEC-PLT-08-01
    In plain words: Super Administrator: unlock a locked platform account.
    @dependencies none
    Class RTM: US-PLT04-004 | ST-PLT04-004-BE-03 | C-PLT04-04 | A01 AC-SEC-PLT-08-01; A09 AC-SEC-PLT-08-01
    """

    def unlock_user(self):
        """
        @method platform_users_router.unlock_user
        @story US-PLT04-004
        """
        # TODO: Only a Super Administrator may add, resend, unlock, change role or remove; Support, tenant roles and no session are refused; tenant credentials never reach the platform routes
        raise NotImplementedError

class platform_users_router:
    """
    @class platform_users_router
    @story US-PLT04-005
    @subtask ST-PLT04-005-BE-05
    @contract C-PLT04-05
    @owasp A01 AC-SEC-PLT-08-01
    @owasp A09 AC-SEC-PLT-08-01
    In plain words: Super Administrator: change the role of another platform administrator.
    @dependencies none
    Class RTM: US-PLT04-005 | ST-PLT04-005-BE-05 | C-PLT04-05 | A01 AC-SEC-PLT-08-01; A09 AC-SEC-PLT-08-01
    """

    def change_role(self):
        """
        @method platform_users_router.change_role
        @story US-PLT04-005
        """
        # TODO: Only a Super Administrator may add, resend, unlock, change role or remove; Support, tenant roles and no session are refused; tenant credentials never reach the platform routes
        raise NotImplementedError

class platform_users_router:
    """
    @class platform_users_router
    @story US-PLT04-006
    @subtask ST-PLT04-006-BE-02
    @contract C-PLT04-06
    @owasp A01 AC-SEC-PLT-08-01
    @owasp A09 AC-SEC-PLT-08-01
    In plain words: Super Administrator: remove a platform administrator.
    @dependencies none
    Class RTM: US-PLT04-006 | ST-PLT04-006-BE-02 | C-PLT04-06 | A01 AC-SEC-PLT-08-01; A09 AC-SEC-PLT-08-01
    """

    def remove_user(self):
        """
        @method platform_users_router.remove_user
        @story US-PLT04-006
        """
        # TODO: Only a Super Administrator may add, resend, unlock, change role or remove; Support, tenant roles and no session are refused; tenant credentials never reach the platform routes
        raise NotImplementedError

