"""
@file     apps/admin_api/routers/monitoring/logs_router.py
@module   Input handling
@description
  Read and filter the tenant's log (console route).
  In plain words: Read and filter the tenant's log (console route). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-07
@lld-file docs/modules/TEN/lld/EPIC-TEN-07/LLD-EPIC-TEN-07-audit-log-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-07/pseudo-code/apps/admin_api/routers/monitoring/logs_router.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN07-002
@subtask  ST-TEN07-002-BE-13
@contract C-TEN07-01
"""

class logs_router:
    """
    @class logs_router
    @story US-TEN07-002
    @subtask ST-TEN07-002-BE-13
    @contract C-TEN07-01
    In plain words: Read and filter the tenant's log (console route).
    @dependencies ApiKeyAuthenticationService.authenticate, CheckLogService.read, DeviceLogPagePresenter.present, DeviceLogQuerySchema.to_filter, KeyVerificationService.verify, LogFilterPolicy.validate, LogQuerySchema, LogQuerySchema.to_filter, LogRowPresenter.present_page, RateLimitService.check, RolePermissionPolicy.allows, SessionAuthenticationService.authenticate, TenantScopeService.scope_for
    Class RTM: US-TEN07-002 | ST-TEN07-002-BE-13 | C-TEN07-01
    """

    def list_logs(self):
        """
        @method logs_router.list_logs
        @story US-TEN07-002
        """
        # TODO: step 1: Guard: session valid and role 20001 or 20002; platform roles refused (A01) (uses `SessionAuthenticationService.authenticate`, `RolePermissionPolicy.allows`)
        # TODO: step 2: Tenant from the session, never from the request (uses `TenantScopeService.scope_for`)
        # TODO: step 3: Schema: types, lengths, characters, `limit` at most 200 (uses `LogQuerySchema`)
        # TODO: step 4: Turn the schema into a checked filter (uses `LogQuerySchema.to_filter`)
        # TODO: step 5: `format=csv` goes to slice C, otherwise one call (uses `CheckLogService.read`)
        # TODO: step 6: Shape the reply, no secret (uses `LogRowPresenter.present_page`)
        # TODO: step 1: Key in `X-API-Key`; refuse missing, wrong, revoked (401); tenant and scope come from the key (A01) (uses `ApiKeyAuthenticationService.authenticate` (uses `KeyVerificationService.verify`, EPIC-TEN-05))
        # TODO: step 2: Require scope `admin`; a device-scope key gets 403 (uses `RolePermissionPolicy.allows`)
        # TODO: step 3: Requests per minute per key; over the limit gives 429 with `Retry-After` (A04) (uses `RateLimitService.check`)
        # TODO: step 4: Same schema rules and the same policy as the console (uses `DeviceLogQuerySchema.to_filter`, `LogFilterPolicy.validate`)
        # TODO: step 5: Same query (uses `CheckLogService.read`)
        # TODO: step 6: Reply in the EPIC-API-05 envelope with `request_id`; no image (uses `DeviceLogPagePresenter.present`)
        raise NotImplementedError

class logs_router:
    """
    @class logs_router
    @story US-TEN07-003
    @subtask ST-TEN07-003-BE-05
    @contract C-TEN07-02
    In plain words: Detail of one check: scores and time by step.
    @dependencies none
    Class RTM: US-TEN07-003 | ST-TEN07-003-BE-05 | C-TEN07-02
    """

    def get_log_detail(self):
        """
        @method logs_router.get_log_detail
        @story US-TEN07-003
        """
        # TODO: steps of logs_router.get_log_detail as the LLD slice describes them
        raise NotImplementedError

class logs_router:
    """
    @class logs_router
    @story US-TEN07-004
    @subtask ST-TEN07-004-BE-05
    @contract C-TEN07-03
    In plain words: Export the filtered log as CSV.
    @dependencies ApiKeyAuthenticationService.authenticate, CheckLogService.read, DeviceLogPagePresenter.present, DeviceLogQuerySchema.to_filter, KeyVerificationService.verify, LogFilterPolicy.validate, LogQuerySchema, LogQuerySchema.to_filter, LogRowPresenter.present_page, RateLimitService.check, RolePermissionPolicy.allows, SessionAuthenticationService.authenticate, TenantScopeService.scope_for
    Class RTM: US-TEN07-004 | ST-TEN07-004-BE-05 | C-TEN07-03
    """

    def list_logs(self):
        """
        @method logs_router.list_logs
        @story US-TEN07-004
        """
        # TODO: step 1: Guard: session valid and role 20001 or 20002; platform roles refused (A01) (uses `SessionAuthenticationService.authenticate`, `RolePermissionPolicy.allows`)
        # TODO: step 2: Tenant from the session, never from the request (uses `TenantScopeService.scope_for`)
        # TODO: step 3: Schema: types, lengths, characters, `limit` at most 200 (uses `LogQuerySchema`)
        # TODO: step 4: Turn the schema into a checked filter (uses `LogQuerySchema.to_filter`)
        # TODO: step 5: `format=csv` goes to slice C, otherwise one call (uses `CheckLogService.read`)
        # TODO: step 6: Shape the reply, no secret (uses `LogRowPresenter.present_page`)
        # TODO: step 1: Key in `X-API-Key`; refuse missing, wrong, revoked (401); tenant and scope come from the key (A01) (uses `ApiKeyAuthenticationService.authenticate` (uses `KeyVerificationService.verify`, EPIC-TEN-05))
        # TODO: step 2: Require scope `admin`; a device-scope key gets 403 (uses `RolePermissionPolicy.allows`)
        # TODO: step 3: Requests per minute per key; over the limit gives 429 with `Retry-After` (A04) (uses `RateLimitService.check`)
        # TODO: step 4: Same schema rules and the same policy as the console (uses `DeviceLogQuerySchema.to_filter`, `LogFilterPolicy.validate`)
        # TODO: step 5: Same query (uses `CheckLogService.read`)
        # TODO: step 6: Reply in the EPIC-API-05 envelope with `request_id`; no image (uses `DeviceLogPagePresenter.present`)
        raise NotImplementedError

