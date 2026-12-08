"""
@file     libs/accounts/services/mfa_enrolment_service.py
@module   Audit and logging
@description
  Person registers the authenticator app and the first code signs them in.
  In plain words: Person registers the authenticator app and the first code signs them in. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/mfa_enrolment_service.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-009
@subtask  ST-LGN01-009-BE-03
@contract C-LGN01-08, C-LGN01-09
"""

class MfaEnrolmentService:
    """
    @class MfaEnrolmentService
    @story US-LGN01-009
    @subtask ST-LGN01-009-BE-03
    @contract C-LGN01-08, C-LGN01-09
    In plain words: Person registers the authenticator app and the first code signs them in.
    @dependencies none
    Class RTM: US-LGN01-009 | ST-LGN01-009-BE-03 | C-LGN01-08, C-LGN01-09
    """

    def start_setup(self):
        """
        @method MfaEnrolmentService.start_setup
        @story US-LGN01-009
        """
        # TODO: steps of MfaEnrolmentService.start_setup as the LLD slice describes them
        raise NotImplementedError

    def register_factor(self):
        """
        @method MfaEnrolmentService.register_factor
        @story US-LGN01-009
        """
        # TODO: steps of MfaEnrolmentService.register_factor as the LLD slice describes them
        raise NotImplementedError

    def build_otpauth_uri(self):
        """
        @method MfaEnrolmentService.build_otpauth_uri
        @story US-LGN01-009
        """
        # TODO: steps of MfaEnrolmentService.build_otpauth_uri as the LLD slice describes them
        raise NotImplementedError

