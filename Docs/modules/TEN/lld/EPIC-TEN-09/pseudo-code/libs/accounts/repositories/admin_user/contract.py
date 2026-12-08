"""
@file     libs/accounts/repositories/admin_user/contract.py
@module   Access control
@description
  List the users of the tenant.
  In plain words: List the users of the tenant. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-09
@lld-file docs/modules/TEN/lld/EPIC-TEN-09/LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-09/pseudo-code/libs/accounts/repositories/admin_user/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN09-001
@subtask  ST-TEN09-001-BE-08
@contract C-TEN09-01
"""

class AdminUserRepository:
    """
    @class AdminUserRepository
    @story US-TEN09-001
    @subtask ST-TEN09-001-BE-08
    @contract C-TEN09-01
    In plain words: List the users of the tenant.
    @dependencies none
    Class RTM: US-TEN09-001 | ST-TEN09-001-BE-08 | C-TEN09-01
    """

    def list_by_tenant(self):
        """
        @method AdminUserRepository.list_by_tenant
        @story US-TEN09-001
        """
        # TODO: steps of AdminUserRepository.list_by_tenant as the LLD slice describes them
        raise NotImplementedError

    def get_in_tenant(self):
        """
        @method AdminUserRepository.get_in_tenant
        @story US-TEN09-001
        """
        # TODO: steps of AdminUserRepository.get_in_tenant as the LLD slice describes them
        raise NotImplementedError

    def create_pending(self):
        """
        @method AdminUserRepository.create_pending
        @story US-TEN09-001
        """
        # TODO: steps of AdminUserRepository.create_pending as the LLD slice describes them
        raise NotImplementedError

    def delete_pending(self):
        """
        @method AdminUserRepository.delete_pending
        @story US-TEN09-001
        """
        # TODO: steps of AdminUserRepository.delete_pending as the LLD slice describes them
        raise NotImplementedError

