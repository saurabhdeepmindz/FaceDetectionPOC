"""
@file     libs/accounts/services/user_invite_service.py
@module   Input handling
@description
  Invite a colleague with a role.
  In plain words: Invite a colleague with a role. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-09
@lld-file docs/modules/TEN/lld/EPIC-TEN-09/LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-09/pseudo-code/libs/accounts/services/user_invite_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN09-002
@subtask  ST-TEN09-002-BE-07
@contract C-TEN09-02
"""

class UserInviteService:
    """
    @class UserInviteService
    @story US-TEN09-002
    @subtask ST-TEN09-002-BE-07
    @contract C-TEN09-02
    @owasp A04 AC-SEC-TEN-16-13
    @owasp A07 AC-SEC-TEN-16-10
    In plain words: Invite a colleague with a role.
    @dependencies AdminUserRepository.create_pending, DuplicateUserException, EmailAddressPolicy.normalise, IdempotencyService.claim, InvitationMailService.send, InvitationService.create_invitation, InviteUserSchema.check_email, RateLimitService.hit, RoleCeilingPolicy.allows_grant, RolePermissionPolicy.allows, SecureTokenService.hash_token, SecureTokenService.new_token, UnitOfWork.run, UserAuditService.record_event, UserPresenter.present_invitation, limit_user_actions, require_user_admin
    Class RTM: US-TEN09-002 | ST-TEN09-002-BE-07 | C-TEN09-02 | A04 AC-SEC-TEN-16-13; A07 AC-SEC-TEN-16-10
    """

    def invite(self):
        """
        @method UserInviteService.invite
        @story US-TEN09-002
        """
        # TODO: step 1: Guards: Administrator of the tenant only; Viewer, platform users refused; rate limit per user; tenant from the session. (uses `require_user_admin`, `limit_user_actions`, `RolePermissionPolicy.allows`, `RateLimitService.hit`)
        # TODO: step 2: Validate e-mail and role; role must be Administrator or Viewer and not above the inviter's own. (uses `InviteUserSchema.check_email`, `EmailAddressPolicy.normalise`, `RoleCeilingPolicy.allows_grant`)
        # TODO: step 3: Claim the `Idempotency-Key`; a replay returns the first result and sends nothing again. (uses `IdempotencyService.claim` (EPIC-SEC-01))
        # TODO: step 4: Open one transaction. (uses `UnitOfWork.run` (EPIC-SEC-01))
        # TODO: step 5: Create the pending user in the inviter's tenant; an e-mail already a user of this tenant is refused naming `email`; an e-mail with an account in another tenant is treated like a new one. (uses `UserInviteService._create_pending_user`, `AdminUserRepository.create_pending`, `DuplicateUserException`)
        # TODO: step 6: Create the invitation: random token, only its hash stored, ends in 7 days, send count 1. (uses `InvitationService.create_invitation`, `SecureTokenService.new_token`, `SecureTokenService.hash_token`)
        # TODO: step 7: Write the audit entry (who, invite, which user, when, result). (uses `UserAuditService.record_event`)
        # TODO: step 8: Send the e-mail inside the time-out; on failure roll back everything and answer that it was not sent. (uses `InvitationMailService.send`)
        # TODO: step 9: Commit and return the pending state with the end date; the link is never in the reply or a log. (uses `UserPresenter.present_invitation`)
        raise NotImplementedError

    def _create_pending_user(self):
        """
        @method UserInviteService._create_pending_user
        @story US-TEN09-002
        """
        # TODO: Invite, resend and cancel pressed twice or replayed give one invitation and one e-mail; a failed step leaves nothing
        raise NotImplementedError

