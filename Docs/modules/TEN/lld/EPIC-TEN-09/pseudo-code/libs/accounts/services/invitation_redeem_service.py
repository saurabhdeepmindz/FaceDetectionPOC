"""
@file     libs/accounts/services/invitation_redeem_service.py
@module   Error handling
@description
  _refuse_one_message [security].
  In plain words: _refuse_one_message [security]. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-09
@lld-file docs/modules/TEN/lld/EPIC-TEN-09/LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-09/pseudo-code/libs/accounts/services/invitation_redeem_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN09-006
@subtask  ST-TEN09-006-BE-04
@contract C-TEN09-06
"""

class InvitationRedeemService:
    """
    @class InvitationRedeemService
    @story US-TEN09-006
    @subtask ST-TEN09-006-BE-04
    @contract C-TEN09-06
    @owasp A07 AC-SEC-TEN-16-07
    In plain words: _refuse_one_message [security].
    @dependencies InvalidLinkException, InvitationRepository.find_by_hash, InvitationService.mark_used, InvitationStatusPolicy.can_move, RedeemInvitationSchema.check_token, SecureTokenService.hash_token, StepTicketPort.issue, UserAuditService.record_event, limit_redeem_by_address
    Class RTM: US-TEN09-006 | ST-TEN09-006-BE-04 | C-TEN09-06 | A07 AC-SEC-TEN-16-07
    """

    def redeem(self):
        """
        @method InvitationRedeemService.redeem
        @story US-TEN09-006
        """
        # TODO: step 1: Rate limit by caller address; check the token shape. (uses `limit_redeem_by_address`, `RedeemInvitationSchema.check_token`)
        # TODO: step 2: Hash the token and find the invitation by hash. The lookup has no tenant yet: it uses one narrow database function that returns only the invitation row for a given hash (Open point D-3). (uses `SecureTokenService.hash_token`, `InvitationRepository.find_by_hash`)
        # TODO: step 3: Refuse with the one message unless the invitation is pending, within 7 days, not replaced and not cancelled; the message never says which case applies. (uses `InvitationStatusPolicy.can_move`, `InvalidLinkException`)
        # TODO: step 4: One transaction: mark used, issue the single-use step ticket, write the audit entry. (uses `InvitationService.mark_used`, `StepTicketPort.issue`, `UserAuditService.record_event`)
        # TODO: step 5: Return the role and the ticket; the token is in no log and no reply.
        raise NotImplementedError

