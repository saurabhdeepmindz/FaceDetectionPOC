"""
@file     libs/accounts/services/link_check_service.py
@module   Audit and logging
@description
  Invitation and reset links are created, checked and used once.
  In plain words: Invitation and reset links are created, checked and used once. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/link_check_service.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-007
@subtask  ST-LGN01-007-BE-04
@contract C-LGN01-06
"""

class LinkCheckService:
    """
    @class LinkCheckService
    @story US-LGN01-007
    @subtask ST-LGN01-007-BE-04
    @contract C-LGN01-06
    @owasp A07 AC-SEC-LGN-01-07
    In plain words: Invitation and reset links are created, checked and used once.
    @dependencies none
    Class RTM: US-LGN01-007 | ST-LGN01-007-BE-04 | C-LGN01-06 | A07 AC-SEC-LGN-01-07
    """

    def check_link(self):
        """
        @method LinkCheckService.check_link
        @story US-LGN01-007
        """
        # TODO: step 1: Limit the call by source; check the token type and length. (uses RateLimitService.check, LinkCheckRequestSchema.validate_token)
        # TODO: step 2: Hash the posted value and find the link; unknown, used, cancelled or past expiry is the one LINK_INVALID answer (control step for AC-SEC-LGN-01-07). (uses SecureTokenService.hash_token, AuthLinkRepository.find_by_hash, LinkInvalidException)
        # TODO: step 3: Check the person is still there and the tenant is not offboarded. (uses AdminUserRepository.get_by_id)
        # TODO: step 4: Set the short flow value and answer with the purpose and next step; change nothing else. (uses FlowValueService.issue, LinkCheckService.next_step_for)
        raise NotImplementedError

    def next_step_for(self):
        """
        @method LinkCheckService.next_step_for
        @story US-LGN01-007
        """
        # TODO: A link is one-time, cannot be guessed, expires, and a newer link cancels the earlier one; a used, expired or cancelled link changes nothing
        raise NotImplementedError

