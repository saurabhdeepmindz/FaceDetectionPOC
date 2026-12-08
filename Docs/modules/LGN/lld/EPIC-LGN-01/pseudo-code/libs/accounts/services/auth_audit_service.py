"""
@file     libs/accounts/services/auth_audit_service.py
@module   Error handling
@description
  Sign-in, lock, reset and registration events are recorded and failed sign-ins raise an alert.
  In plain words: Sign-in, lock, reset and registration events are recorded and failed sign-ins raise an alert. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/auth_audit_service.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-006
@subtask  ST-LGN01-006-BE-01
"""

class AuthAuditService:
    """
    @class AuthAuditService
    @story US-LGN01-006
    @subtask ST-LGN01-006-BE-01
    @owasp A09 AC-SEC-LGN-01-16
    In plain words: Sign-in, lock, reset and registration events are recorded and failed sign-ins raise an alert.
    @dependencies none
    Class RTM: US-LGN01-006 | ST-LGN01-006-BE-01 | no contract | A09 AC-SEC-LGN-01-16
    """

    def record_sign_in(self):
        """
        @method AuthAuditService.record_sign_in
        @story US-LGN01-006
        """
        # TODO: Every sign-in, lock, unlock, reset request, approval, password set and registration is written with who, what, when and result, never a password or code
        raise NotImplementedError

    def record_lock(self):
        """
        @method AuthAuditService.record_lock
        @story US-LGN01-006
        """
        # TODO: Every sign-in, lock, unlock, reset request, approval, password set and registration is written with who, what, when and result, never a password or code
        raise NotImplementedError

    def record_unlock(self):
        """
        @method AuthAuditService.record_unlock
        @story US-LGN01-006
        """
        # TODO: Every sign-in, lock, unlock, reset request, approval, password set and registration is written with who, what, when and result, never a password or code
        raise NotImplementedError

    def record_reset_request(self):
        """
        @method AuthAuditService.record_reset_request
        @story US-LGN01-006
        """
        # TODO: Every sign-in, lock, unlock, reset request, approval, password set and registration is written with who, what, when and result, never a password or code
        raise NotImplementedError

    def record_approval(self):
        """
        @method AuthAuditService.record_approval
        @story US-LGN01-006
        """
        # TODO: Every sign-in, lock, unlock, reset request, approval, password set and registration is written with who, what, when and result, never a password or code
        raise NotImplementedError

    def record_password_set(self):
        """
        @method AuthAuditService.record_password_set
        @story US-LGN01-006
        """
        # TODO: Every sign-in, lock, unlock, reset request, approval, password set and registration is written with who, what, when and result, never a password or code
        raise NotImplementedError

    def record_registration(self):
        """
        @method AuthAuditService.record_registration
        @story US-LGN01-006
        """
        # TODO: Every sign-in, lock, unlock, reset request, approval, password set and registration is written with who, what, when and result, never a password or code
        raise NotImplementedError

    def count_failed_sign_ins(self):
        """
        @method AuthAuditService.count_failed_sign_ins
        @story US-LGN01-006
        """
        # TODO: Every sign-in, lock, unlock, reset request, approval, password set and registration is written with who, what, when and result, never a password or code
        raise NotImplementedError

