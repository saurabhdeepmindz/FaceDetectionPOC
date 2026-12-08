"""
@file     apps/recognition_api/dependencies/admin_scope_dependency.py
@module   Configuration and delivery
@description
  List and create keys with an administrator-scope key.
  In plain words: List and create keys with an administrator-scope key. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@lld-file docs/modules/TEN/lld/EPIC-TEN-05/LLD-EPIC-TEN-05-api-keys-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-05/pseudo-code/apps/recognition_api/dependencies/admin_scope_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN05-005
@subtask  ST-TEN05-005-BE-01
@contract C-TEN05-04
"""

class AdminScopeDependency:
    """
    @class AdminScopeDependency
    @story US-TEN05-005
    @subtask ST-TEN05-005-BE-01
    @contract C-TEN05-04
    @owasp A01 AC-SEC-TEN-12-03
    In plain words: List and create keys with an administrator-scope key.
    @dependencies KeyAuditService.record_refused, KeyVerificationService.verify, api_key_dependency
    Class RTM: US-TEN05-005 | ST-TEN05-005-BE-01 | C-TEN05-04 | A01 AC-SEC-TEN-12-03
    """

    def require_admin_scope(self):
        """
        @method AdminScopeDependency.require_admin_scope
        @story US-TEN05-005
        """
        # TODO: step 1: Verify the key through the platform dependency (header only) (uses `api_key_dependency` (EPIC-SEC-01) -> `KeyVerificationService.verify`)
        # TODO: step 2: Require scope `admin`; a device-scope key gets FORBIDDEN and the attempt is audited (uses `KeyAuditService.record_refused`)
        # TODO: step 3: Return the caller: tenant id and the id of the presented key
        raise NotImplementedError

