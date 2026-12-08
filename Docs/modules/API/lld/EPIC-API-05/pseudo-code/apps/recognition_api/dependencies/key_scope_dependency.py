"""
@file     apps/recognition_api/dependencies/key_scope_dependency.py
@module   Security test set
@description
  Key routes need an admin-scope key.
  In plain words: Key routes need an admin-scope key. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-05/pseudo-code/apps/recognition_api/dependencies/key_scope_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-API05-007
@subtask  ST-API05-007-BE-01
@contract C-API05-07, C-TEN-05, C-TEN05-05
"""

class KeyScopeDependency:
    """
    @class KeyScopeDependency
    @story US-API05-007
    @subtask ST-API05-007-BE-01
    @contract C-API05-07, C-TEN-05, C-TEN05-05
    @owasp A01 AC-SEC-API-05-03
    In plain words: Key routes need an admin-scope key.
    @dependencies AuditService.record
    Class RTM: US-API05-007 | ST-API05-007-BE-01 | C-API05-07, C-TEN-05, C-TEN05-05 | A01 AC-SEC-API-05-03
    """

    def require_admin(self):
        """
        @method KeyScopeDependency.require_admin
        @story US-API05-007
        """
        # TODO: step 1: Read the scope from the key context. (uses `AuditService.record`)
        # TODO: step 2: Control (A01, AC-SEC-API-05-03): a `device` scope gets 403 `FORBIDDEN`, and a security-log entry through `AuditService.record`; only `admin` passes. (uses `AuditService.record`)
        # TODO: step 3: The key services of EPIC-TEN-05 are called only after this check. (uses `AuditService.record`)
        raise NotImplementedError

