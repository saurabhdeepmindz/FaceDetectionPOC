"""
@file     apps/admin_api/dependencies/key_access_dependency.py
@module   Access control
@description
  List the tenant's API keys (server).
  In plain words: List the tenant's API keys (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@lld-file docs/modules/TEN/lld/EPIC-TEN-05/LLD-EPIC-TEN-05-api-keys-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-05/pseudo-code/apps/admin_api/dependencies/key_access_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN05-001
@subtask  ST-TEN05-001-BE-14
@contract C-TEN05-01
"""

class KeyAccessDependency:
    """
    @class KeyAccessDependency
    @story US-TEN05-001
    @subtask ST-TEN05-001-BE-14
    @contract C-TEN05-01
    @owasp A01 AC-SEC-TEN-12-01
    In plain words: part of List the tenant's API keys (server).
    @dependencies none
    Class RTM: US-TEN05-001 | ST-TEN05-001-BE-14 | C-TEN05-01 | A01 AC-SEC-TEN-12-01
    """

    def require_read(self):
        """
        @method KeyAccessDependency.require_read
        @story US-TEN05-001
        """
        # TODO: Viewer cannot create or revoke even by calling the API; the refusal is recorded
        raise NotImplementedError

    def build_key_service(self):
        """
        @method KeyAccessDependency.build_key_service
        @story US-TEN05-001
        """
        # TODO: Viewer cannot create or revoke even by calling the API; the refusal is recorded
        raise NotImplementedError

class key_access_dependency:
    """
    @class key_access_dependency
    @story US-TEN05-001
    @subtask ST-TEN05-001-BE-14
    @contract C-TEN05-01
    In plain words: part of List the tenant's API keys (server).
    @dependencies none
    Class RTM: US-TEN05-001 | ST-TEN05-001-BE-14 | C-TEN05-01
    """

    def run(self):
        """
        @method key_access_dependency.run
        @story US-TEN05-001
        """
        # TODO: steps of key_access_dependency.run as the LLD slice describes them
        raise NotImplementedError

class KeyAccessDependency:
    """
    @class KeyAccessDependency
    @story US-TEN05-002
    @subtask ST-TEN05-002-BE-12
    @contract C-TEN05-02
    @owasp A01 AC-SEC-TEN-12-01
    In plain words: Create an API key and return the secret once (server).
    @dependencies none
    Class RTM: US-TEN05-002 | ST-TEN05-002-BE-12 | C-TEN05-02 | A01 AC-SEC-TEN-12-01
    """

    def require_write(self):
        """
        @method KeyAccessDependency.require_write
        @story US-TEN05-002
        """
        # TODO: Viewer cannot create or revoke even by calling the API; the refusal is recorded
        raise NotImplementedError

