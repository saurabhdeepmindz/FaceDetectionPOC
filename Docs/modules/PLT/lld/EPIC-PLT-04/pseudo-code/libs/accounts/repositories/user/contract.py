"""
@file     libs/accounts/repositories/user/contract.py
@module   Access control
@description
  add methods list_platform.
  In plain words: add methods list_platform. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-04
@lld-file docs/modules/PLT/lld/EPIC-PLT-04/LLD-EPIC-PLT-04-platform-administrators-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-04/pseudo-code/libs/accounts/repositories/user/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT04-001
@subtask  ST-PLT04-001-BE-04
"""

class UserRepository:
    """
    @class UserRepository
    @story US-PLT04-001
    @subtask ST-PLT04-001-BE-04
    In plain words: add methods list_platform.
    @dependencies none
    Class RTM: US-PLT04-001 | ST-PLT04-001-BE-04 | no contract
    """

    def get(self):
        """
        @method UserRepository.get
        @story US-PLT04-001
        """
        # TODO: steps of UserRepository.get as the LLD slice describes them
        raise NotImplementedError

    def find_platform_by_email(self):
        """
        @method UserRepository.find_platform_by_email
        @story US-PLT04-001
        """
        # TODO: steps of UserRepository.find_platform_by_email as the LLD slice describes them
        raise NotImplementedError

    def lock_active_super_admins(self):
        """
        @method UserRepository.lock_active_super_admins
        @story US-PLT04-001
        """
        # TODO: steps of UserRepository.lock_active_super_admins as the LLD slice describes them
        raise NotImplementedError

    def set_role(self):
        """
        @method UserRepository.set_role
        @story US-PLT04-001
        """
        # TODO: steps of UserRepository.set_role as the LLD slice describes them
        raise NotImplementedError

    def set_status(self):
        """
        @method UserRepository.set_status
        @story US-PLT04-001
        """
        # TODO: steps of UserRepository.set_status as the LLD slice describes them
        raise NotImplementedError

