"""
@file     apps/recognition_api/routers/keys/keys_router.py
@module   Configuration and delivery
@description
  List and create keys with an administrator-scope key.
  In plain words: List and create keys with an administrator-scope key. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@lld-file docs/modules/TEN/lld/EPIC-TEN-05/LLD-EPIC-TEN-05-api-keys-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-05/pseudo-code/apps/recognition_api/routers/keys/keys_router.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN05-005
@subtask  ST-TEN05-005-BE-05
@contract C-TEN05-04
"""

class keys_router:
    """
    @class keys_router
    @story US-TEN05-005
    @subtask ST-TEN05-005-BE-05
    @contract C-TEN05-04
    In plain words: List and create keys with an administrator-scope key.
    @dependencies none
    Class RTM: US-TEN05-005 | ST-TEN05-005-BE-05 | C-TEN05-04
    """

    def list_keys(self):
        """
        @method keys_router.list_keys
        @story US-TEN05-005
        """
        # TODO: steps of keys_router.list_keys as the LLD slice describes them
        raise NotImplementedError

    def create_key(self):
        """
        @method keys_router.create_key
        @story US-TEN05-005
        """
        # TODO: steps of keys_router.create_key as the LLD slice describes them
        raise NotImplementedError

class keys_router:
    """
    @class keys_router
    @story US-TEN05-006
    @subtask ST-TEN05-006-BE-04
    @contract C-TEN05-06
    In plain words: Revoke a key with an administrator-scope key; a key cannot revoke itself.
    @dependencies none
    Class RTM: US-TEN05-006 | ST-TEN05-006-BE-04 | C-TEN05-06
    """

    def revoke_key(self):
        """
        @method keys_router.revoke_key
        @story US-TEN05-006
        """
        # TODO: steps of keys_router.revoke_key as the LLD slice describes them
        raise NotImplementedError

