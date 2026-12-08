"""
@file     libs/accounts/services/invitation_link_service.py
@module   Session and credentials
@description
  (7 days, hashed, cancels the earlier link),  (one use); table.
  In plain words: (7 days, hashed, cancels the earlier link),  (one use); table. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/services/invitation_link_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-07
"""

class InvitationLinkService:
    """
    @class InvitationLinkService
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-07
    @owasp A07 AC-SEC-PLT-37
    In plain words: part of (7 days, hashed, cancels the earlier link),  (one use); table.
    @dependencies ClockService.add_days, InvitationLinkRepository, SecureTokenService
    Class RTM: US-SEC01-014 | ST-SEC01-014-BE-07 | no contract | A07 AC-SEC-PLT-37
    """

    def issue(self, user_id, purpose):
        """
        @method InvitationLinkService.issue
        @story US-SEC01-014
        """
        # TODO: step 1: Cancel the earlier open link of the user, then store the hash of a new token with an expiry 7 days ahead (uses `SecureTokenService`, `ClockService.add_days`)
        raise NotImplementedError

    def consume(self, raw_token):
        """
        @method InvitationLinkService.consume
        @story US-SEC01-014
        """
        # TODO: step 1: Find by hash; refuse when used, cancelled or expired; mark used in the same step (uses `InvitationLinkRepository`)
        raise NotImplementedError

class InvitationLinkRepository:
    """
    @class InvitationLinkRepository
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-07
    In plain words: part of (7 days, hashed, cancels the earlier link),  (one use); table.
    @dependencies none
    Class RTM: US-SEC01-014 | ST-SEC01-014-BE-07 | no contract
    """

    def run(self):
        """
        @method InvitationLinkRepository.run
        @story US-SEC01-014
        """
        # TODO: steps of InvitationLinkRepository.run as the LLD slice describes them
        raise NotImplementedError

