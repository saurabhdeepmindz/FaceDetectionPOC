"""
@file     libs/accounts/services/user_service.py
@module   Access control
@description
  Access control: a role change applies at once and is audited.
  In plain words: Access control: a role change applies at once and is audited. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/services/user_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-004, US-SEC01-014
@subtask  ST-SEC01-004-BE-01
"""

class UserService:
    """
    @class UserService
    @story US-SEC01-004, US-SEC01-014
    @subtask ST-SEC01-004-BE-01
    @owasp A01 AC-SEC-PLT-04
    In plain words: Access control: a role change applies at once and is audited.
    @dependencies AuditService.record, RolePermissionPolicy, UnitOfWorkService.run, UserRepository.set_role
    Class RTM: US-SEC01-004, US-SEC01-014 | ST-SEC01-004-BE-01 | no contract | A01 AC-SEC-PLT-04
    """

    def change_role(self, actor, user_id, new_role):
        """
        @method UserService.change_role
        @story US-SEC01-004, US-SEC01-014
        """
        # TODO: step 1: Check the target role is a `RoleCode` and the actor may set it (a tenant admin cannot set a platform role) (uses `RolePermissionPolicy`)
        # TODO: step 2: Save the role in one unit of work (uses `UnitOfWorkService.run`, `UserRepository.set_role`)
        # TODO: step 3: Write the audit entry with old role, new role, who, when; the next request reads the new role (uses `AuditService.record`)
        raise NotImplementedError

    def unlock_account(self, actor, user_id):
        """
        @method UserService.unlock_account
        @story US-SEC01-004, US-SEC01-014
        """
        # TODO: Role change applies on the next request (role read every request)
        raise NotImplementedError

    def create_user(self, actor, data):
        """
        @method UserService.create_user
        @story US-SEC01-004, US-SEC01-014
        """
        # TODO: Role change applies on the next request (role read every request)
        raise NotImplementedError

