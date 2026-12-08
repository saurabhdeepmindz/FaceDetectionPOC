"""
@file     libs/api_keys/errors/self_revoke_exception.py
@module   Configuration and delivery
@description
  Revoke a key with an administrator-scope key; a key cannot revoke itself.
  In plain words: Revoke a key with an administrator-scope key; a key cannot revoke itself. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@lld-file docs/modules/TEN/lld/EPIC-TEN-05/LLD-EPIC-TEN-05-api-keys-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-05/pseudo-code/libs/api_keys/errors/self_revoke_exception.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN05-006
@subtask  ST-TEN05-006-BE-02
@contract C-TEN05-06
"""

class SelfRevokeException:
    """
    @class SelfRevokeException
    @story US-TEN05-006
    @subtask ST-TEN05-006-BE-02
    @contract C-TEN05-06
    In plain words: Revoke a key with an administrator-scope key; a key cannot revoke itself.
    @dependencies none
    Class RTM: US-TEN05-006 | ST-TEN05-006-BE-02 | C-TEN05-06
    """

    def run(self):
        """
        @method SelfRevokeException.run
        @story US-TEN05-006
        """
        # TODO: steps of SelfRevokeException.run as the LLD slice describes them
        raise NotImplementedError

