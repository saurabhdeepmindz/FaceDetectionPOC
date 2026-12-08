"""
@file     apps/admin_api/routers/accounts/users_router.py
@module   Access control
@description
  List the users of the tenant.
  In plain words: List the users of the tenant. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-09
@lld-file docs/modules/TEN/lld/EPIC-TEN-09/LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-09/pseudo-code/apps/admin_api/routers/accounts/users_router.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN09-001
@subtask  ST-TEN09-001-BE-01
@contract C-TEN09-01
"""

class users_router:
    """
    @class users_router
    @story US-TEN09-001
    @subtask ST-TEN09-001-BE-01
    @contract C-TEN09-01
    @owasp A05 AC-SEC-TEN-16-17
    In plain words: List the users of the tenant.
    @dependencies RolePermissionPolicy.allows, SessionAuthenticationService.authenticate, TenantScopeService.tenant_for, UserListQuerySchema.check_limit, UserPresenter.present_list, UserService.list_users, require_user_reader
    Class RTM: US-TEN09-001 | ST-TEN09-001-BE-01 | C-TEN09-01 | A05 AC-SEC-TEN-16-17
    """

    def list_users(self):
        """
        @method users_router.list_users
        @story US-TEN09-001
        """
        # TODO: step 1: Guards: session, role (Administrator or Viewer of a tenant), tenant from the session; platform users refused and the refusal audited. (uses `require_user_reader`, `SessionAuthenticationService.authenticate`, `RolePermissionPolicy.allows`, `TenantScopeService.tenant_for`)
        # TODO: step 2: Check `limit` and `cursor`; a tenant or user id in the query is ignored and recorded. (uses `UserListQuerySchema.check_limit`)
        # TODO: step 3: One service call. (uses `UserService.list_users`)
        # TODO: step 4: Present: name or e-mail, role, second-factor state, pending invitation (status, end date); no password, hash, secret, link or token; `Cache-Control: no-store`. (uses `UserPresenter.present_list`)
        raise NotImplementedError

class users_router:
    """
    @class users_router
    @story US-TEN09-002
    @subtask ST-TEN09-002-BE-01
    @contract C-TEN09-02
    @owasp A05 AC-SEC-TEN-16-17
    In plain words: same file as S1.
    @dependencies none
    Class RTM: US-TEN09-002 | ST-TEN09-002-BE-01 | C-TEN09-02 | A05 AC-SEC-TEN-16-17
    """

    def invite_user(self):
        """
        @method users_router.invite_user
        @story US-TEN09-002
        """
        # TODO: Any failure answers with the standard failure body, no stack, query or path
        raise NotImplementedError

class users_router:
    """
    @class users_router
    @story US-TEN09-003
    @subtask ST-TEN09-003-BE-01
    @contract C-TEN09-03
    @owasp A05 AC-SEC-TEN-16-17
    In plain words: same file as S1.
    @dependencies AdminUserRepository.get_in_tenant, IdempotencyService.claim, InvitationMailService.send, InvitationService.replace_invitation, InvitationStatusPolicy.can_move, UserAuditService.record_event, limit_user_actions, require_user_admin
    Class RTM: US-TEN09-003 | ST-TEN09-003-BE-01 | C-TEN09-03 | A05 AC-SEC-TEN-16-17
    """

    def resend_invitation(self):
        """
        @method users_router.resend_invitation
        @story US-TEN09-003
        """
        # TODO: step 1: Guards and rate limit as S2; load the user and its invitation by id inside the tenant (another tenant's id answers like an unknown id). (uses `require_user_admin`, `limit_user_actions`, `AdminUserRepository.get_in_tenant`)
        # TODO: step 2: Refuse unless the invitation is pending. (uses `InvitationStatusPolicy.can_move`)
        # TODO: step 3: Claim the `Idempotency-Key`; one transaction: earlier link replaced, new random link, hash and end date stored, send count plus one, audit entry. (uses `IdempotencyService.claim`, `InvitationService.replace_invitation`, `UserAuditService.record_event`)
        # TODO: step 4: Send the e-mail; on failure roll back so the earlier link still works. (uses `InvitationMailService.send`)
        raise NotImplementedError

class users_router:
    """
    @class users_router
    @story US-TEN09-004
    @subtask ST-TEN09-004-BE-01
    @contract C-TEN09-04
    @owasp A05 AC-SEC-TEN-16-17
    In plain words: same file as S1.
    @dependencies AdminUserRepository.delete_pending, AdminUserRepository.get_in_tenant, InvitationService.cancel, UserAuditService.record_event, require_user_admin
    Class RTM: US-TEN09-004 | ST-TEN09-004-BE-01 | C-TEN09-04 | A05 AC-SEC-TEN-16-17
    """

    def cancel_invitation(self):
        """
        @method users_router.cancel_invitation
        @story US-TEN09-004
        """
        # TODO: step 1: Guards and rate limit; load the user and its invitation inside the tenant. (uses `require_user_admin`, `AdminUserRepository.get_in_tenant`)
        # TODO: step 2: Pending: one transaction marks the invitation cancelled, removes the pending user, writes the audit entry. Already cancelled: same result, nothing changes. Used or expired: refused. (uses `InvitationService.cancel`, `AdminUserRepository.delete_pending`, `UserAuditService.record_event`)
        raise NotImplementedError

class users_router:
    """
    @class users_router
    @story US-TEN09-005
    @subtask ST-TEN09-005-BE-01
    @contract C-TEN09-05
    @owasp A05 AC-SEC-TEN-16-17
    In plain words: same file as S1.
    @dependencies none
    Class RTM: US-TEN09-005 | ST-TEN09-005-BE-01 | C-TEN09-05 | A05 AC-SEC-TEN-16-17
    """

    def reset_mfa(self):
        """
        @method users_router.reset_mfa
        @story US-TEN09-005
        """
        # TODO: Any failure answers with the standard failure body, no stack, query or path
        raise NotImplementedError

