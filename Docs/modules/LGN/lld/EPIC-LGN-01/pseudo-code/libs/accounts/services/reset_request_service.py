"""
@file     libs/accounts/services/reset_request_service.py
@module   Configuration and delivery
@description
  Person asks for an administrator-approved reset of the password or the app.
  In plain words: Person asks for an administrator-approved reset of the password or the app. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/reset_request_service.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-010
@subtask  ST-LGN01-010-BE-03
@contract C-LGN01-10
"""

class ResetRequestService:
    """
    @class ResetRequestService
    @story US-LGN01-010
    @subtask ST-LGN01-010-BE-03
    @contract C-LGN01-10
    @owasp A07 AC-SEC-LGN-01-03
    In plain words: Person asks for an administrator-approved reset of the password or the app.
    @dependencies none
    Class RTM: US-LGN01-010 | ST-LGN01-010-BE-03 | C-LGN01-10 | A07 AC-SEC-LGN-01-03
    """

    def request_reset(self):
        """
        @method ResetRequestService.request_reset
        @story US-LGN01-010
        """
        # TODO: step 1: Limit by source and username; check username and kind (control step for AC-SEC-LGN-01-03 and 13). (uses RateLimitService.check, ResetRequestSchema.validate_username, ResetRequestSchema.validate_kind)
        # TODO: step 2: Find the account; if found cancel earlier open requests and record the new one with its kind. (uses AdminUserRepository.get_by_username, ResetRequestRepository.cancel_open_for_user, ResetRequestRepository.insert)
        # TODO: step 3: Answer 202 with the same text whether or not an account was found; audit only when found. (uses AuthAuditService.record_reset_request)
        raise NotImplementedError

