"""
@file     apps/admin_api/routers/workspace/keys_router.py
@module   Access control
@description
  List the tenant's API keys (server).
  In plain words: List the tenant's API keys (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@lld-file docs/modules/TEN/lld/EPIC-TEN-05/LLD-EPIC-TEN-05-api-keys-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-05/pseudo-code/apps/admin_api/routers/workspace/keys_router.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN05-001
@subtask  ST-TEN05-001-BE-15
@contract C-TEN05-01
"""

class keys_router:
    """
    @class keys_router
    @story US-TEN05-001
    @subtask ST-TEN05-001-BE-15
    @contract C-TEN05-01
    In plain words: List the tenant's API keys (server).
    @dependencies none
    Class RTM: US-TEN05-001 | ST-TEN05-001-BE-15 | C-TEN05-01
    """

    def list_keys(self):
        """
        @method keys_router.list_keys
        @story US-TEN05-001
        """
        # TODO: steps of keys_router.list_keys as the LLD slice describes them
        raise NotImplementedError

class keys_router:
    """
    @class keys_router
    @story US-TEN05-002
    @subtask ST-TEN05-002-BE-13
    @contract C-TEN05-02
    In plain words: Create an API key and return the secret once (server).
    @dependencies none
    Class RTM: US-TEN05-002 | ST-TEN05-002-BE-13 | C-TEN05-02
    """

    def create_key(self):
        """
        @method keys_router.create_key
        @story US-TEN05-002
        """
        # TODO: steps of keys_router.create_key as the LLD slice describes them
        raise NotImplementedError

class keys_router:
    """
    @class keys_router
    @story US-TEN05-003
    @subtask ST-TEN05-003-BE-07
    @contract C-TEN05-03
    In plain words: Revoke an API key at once (server).
    @dependencies none
    Class RTM: US-TEN05-003 | ST-TEN05-003-BE-07 | C-TEN05-03
    """

    def revoke_key(self):
        """
        @method keys_router.revoke_key
        @story US-TEN05-003
        """
        # TODO: steps of keys_router.revoke_key as the LLD slice describes them
        raise NotImplementedError

