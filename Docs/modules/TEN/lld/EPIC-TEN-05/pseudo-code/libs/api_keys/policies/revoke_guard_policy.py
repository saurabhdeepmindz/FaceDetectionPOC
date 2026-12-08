"""
@file     libs/api_keys/policies/revoke_guard_policy.py
@module   Configuration and delivery
@description
  Revoke a key with an administrator-scope key; a key cannot revoke itself.
  In plain words: Revoke a key with an administrator-scope key; a key cannot revoke itself. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@lld-file docs/modules/TEN/lld/EPIC-TEN-05/LLD-EPIC-TEN-05-api-keys-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-05/pseudo-code/libs/api_keys/policies/revoke_guard_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN05-006
@subtask  ST-TEN05-006-BE-01
@contract C-TEN05-06
"""

class RevokeGuardPolicy:
    """
    @class RevokeGuardPolicy
    @story US-TEN05-006
    @subtask ST-TEN05-006-BE-01
    @contract C-TEN05-06
    @owasp A01 AC-SEC-TEN-12-03
    In plain words: Revoke a key with an administrator-scope key; a key cannot revoke itself.
    @dependencies none
    Class RTM: US-TEN05-006 | ST-TEN05-006-BE-01 | C-TEN05-06 | A01 AC-SEC-TEN-12-03
    """

    def check_not_self(self):
        """
        @method RevokeGuardPolicy.check_not_self
        @story US-TEN05-006
        """
        # TODO: An administrator-scope key cannot revoke itself
        raise NotImplementedError

