"""
@file     libs/accounts/services/platform_user_role_service.py
@module   Configuration and delivery
@description
  Super Administrator: change the role of another platform administrator.
  In plain words: Super Administrator: change the role of another platform administrator. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-04
@lld-file docs/modules/PLT/lld/EPIC-PLT-04/LLD-EPIC-PLT-04-platform-administrators-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-04/pseudo-code/libs/accounts/services/platform_user_role_service.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT04-005
@subtask  ST-PLT04-005-BE-04
@contract C-PLT04-05, C-PLT04-06
"""

class PlatformUserRoleService:
    """
    @class PlatformUserRoleService
    @story US-PLT04-005
    @subtask ST-PLT04-005-BE-04
    @contract C-PLT04-05, C-PLT04-06
    @owasp A01 AC-SEC-PLT-08-02
    @owasp A07 AC-SEC-PLT-08-02
    @owasp A04 AC-SEC-PLT-08-03
    In plain words: Super Administrator: change the role of another platform administrator.
    @dependencies none
    Class RTM: US-PLT04-005 | ST-PLT04-005-BE-04 | C-PLT04-05, C-PLT04-06 | A01 AC-SEC-PLT-08-02; A07 AC-SEC-PLT-08-02; A04 AC-SEC-PLT-08-03
    """

    def change_role(self):
        """
        @method PlatformUserRoleService.change_role
        @story US-PLT04-005
        """
        # TODO: step 1: Guard; the body holds only role, one of two values; the target is not the caller (uses PlatformUserRoleSchema.validate_role)
        # TODO: step 2: Open a unit of work and lock the active Super Administrator rows (uses DatabaseUserRepository.lock_active_super_admins)
        # TODO: step 3: Ask whether at least one active Super Administrator remains; an error refuses (uses LastSuperAdminPolicy.assert_allowed)
        # TODO: step 4: Save the role; the role is read from the store on every request (uses DatabaseUserRepository.set_role)
        # TODO: step 5: Audit entry with who, what, when, result (uses PlatformAuditRecorder.record_action)
        raise NotImplementedError

    def remove_user(self):
        """
        @method PlatformUserRoleService.remove_user
        @story US-PLT04-005
        """
        # TODO: step 1: Guard; target is not the caller (409 SELF_CHANGE) (uses Reuse PlatformRoleDependency (EPIC-SEC-01))
        # TODO: step 2: Lock active Super Administrator rows; policy check, fail closed (uses DatabaseUserRepository.lock_active_super_admins, LastSuperAdminPolicy.assert_allowed)
        # TODO: step 3: Deactivate the user (not delete) (uses DatabaseUserRepository.set_status)
        # TODO: step 4: End every session and refresh value of the user (uses SessionRevocationPort.end_all_for_user)
        # TODO: step 5: Audit entry; commit; any failure undoes all (uses PlatformAuditRecorder.record_action)
        raise NotImplementedError

class PlatformUserRoleService:
    """
    @class PlatformUserRoleService
    @story US-PLT04-006
    @subtask ST-PLT04-006-BE-03
    @contract C-PLT04-06
    @owasp A01 AC-SEC-PLT-08-02
    @owasp A07 AC-SEC-PLT-08-02
    @owasp A04 AC-SEC-PLT-08-03
    In plain words: Super Administrator: remove a platform administrator.
    @dependencies none
    Class RTM: US-PLT04-006 | ST-PLT04-006-BE-03 | C-PLT04-06 | A01 AC-SEC-PLT-08-02; A07 AC-SEC-PLT-08-02; A04 AC-SEC-PLT-08-03
    """

    def remove_user(self):
        """
        @method PlatformUserRoleService.remove_user
        @story US-PLT04-006
        """
        # TODO: step 1: Guard; target is not the caller (409 SELF_CHANGE) (uses Reuse PlatformRoleDependency (EPIC-SEC-01))
        # TODO: step 2: Lock active Super Administrator rows; policy check, fail closed (uses DatabaseUserRepository.lock_active_super_admins, LastSuperAdminPolicy.assert_allowed)
        # TODO: step 3: Deactivate the user (not delete) (uses DatabaseUserRepository.set_status)
        # TODO: step 4: End every session and refresh value of the user (uses SessionRevocationPort.end_all_for_user)
        # TODO: step 5: Audit entry; commit; any failure undoes all (uses PlatformAuditRecorder.record_action)
        raise NotImplementedError

