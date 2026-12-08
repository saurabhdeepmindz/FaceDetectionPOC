"""
@file     apps/admin_api/dependencies/platform_users_dependency.py
@module   Access control
@description
  Super Administrator: list platform administrators with role, second factor and state.
  In plain words: Super Administrator: list platform administrators with role, second factor and state. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-04
@lld-file docs/modules/PLT/lld/EPIC-PLT-04/LLD-EPIC-PLT-04-platform-administrators-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-04/pseudo-code/apps/admin_api/dependencies/platform_users_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT04-001
@subtask  ST-PLT04-001-BE-10
@contract C-PLT04-01
"""

class platform_users_dependency:
    """
    @class platform_users_dependency
    @story US-PLT04-001
    @subtask ST-PLT04-001-BE-10
    @contract C-PLT04-01
    In plain words: Super Administrator: list platform administrators with role, second factor and state.
    @dependencies none
    Class RTM: US-PLT04-001 | ST-PLT04-001-BE-10 | C-PLT04-01
    """

    def get_query_service(self):
        """
        @method platform_users_dependency.get_query_service
        @story US-PLT04-001
        """
        # TODO: steps of platform_users_dependency.get_query_service as the LLD slice describes them
        raise NotImplementedError

    def get_invitation_service(self):
        """
        @method platform_users_dependency.get_invitation_service
        @story US-PLT04-001
        """
        # TODO: steps of platform_users_dependency.get_invitation_service as the LLD slice describes them
        raise NotImplementedError

    def get_role_service(self):
        """
        @method platform_users_dependency.get_role_service
        @story US-PLT04-001
        """
        # TODO: steps of platform_users_dependency.get_role_service as the LLD slice describes them
        raise NotImplementedError

    def get_lock_service(self):
        """
        @method platform_users_dependency.get_lock_service
        @story US-PLT04-001
        """
        # TODO: steps of platform_users_dependency.get_lock_service as the LLD slice describes them
        raise NotImplementedError

    def require_idempotency(self):
        """
        @method platform_users_dependency.require_idempotency
        @story US-PLT04-001
        """
        # TODO: steps of platform_users_dependency.require_idempotency as the LLD slice describes them
        raise NotImplementedError

