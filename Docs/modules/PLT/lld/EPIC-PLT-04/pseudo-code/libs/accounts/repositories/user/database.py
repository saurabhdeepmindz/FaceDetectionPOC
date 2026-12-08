"""
@file     libs/accounts/repositories/user/database.py
@module   Access control
@description
  .get; .find_platform_by_email; .lock_active_super_admins; .set_role; .set_status.
  In plain words: .get; .find_platform_by_email; .lock_active_super_admins; .set_role; .set_status. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-04
@lld-file docs/modules/PLT/lld/EPIC-PLT-04/LLD-EPIC-PLT-04-platform-administrators-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-04/pseudo-code/libs/accounts/repositories/user/database.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT04-001
@subtask  ST-PLT04-001-BE-05
"""

class DatabaseUserRepository:
    """
    @class DatabaseUserRepository
    @story US-PLT04-001
    @subtask ST-PLT04-001-BE-05
    In plain words: .get; .find_platform_by_email; .lock_active_super_admins; .set_role; .set_status.
    @dependencies none
    Class RTM: US-PLT04-001 | ST-PLT04-001-BE-05 | no contract
    """

    def list_platform(self):
        """
        @method DatabaseUserRepository.list_platform
        @story US-PLT04-001
        """
        # TODO: steps of DatabaseUserRepository.list_platform as the LLD slice describes them
        raise NotImplementedError

