"""
@file     libs/api_keys/policies/key_state_policy.py
@module   Session and credentials
@description
  Revoke an API key at once (server).
  In plain words: Revoke an API key at once (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@lld-file docs/modules/TEN/lld/EPIC-TEN-05/LLD-EPIC-TEN-05-api-keys-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-05/pseudo-code/libs/api_keys/policies/key_state_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN05-003
@subtask  ST-TEN05-003-BE-01
@contract C-TEN05-03
"""

class KeyStatePolicy:
    """
    @class KeyStatePolicy
    @story US-TEN05-003
    @subtask ST-TEN05-003-BE-01
    @contract C-TEN05-03
    @owasp A04 AC-SEC-TEN-12-08
    @owasp A04 AC-SEC-TEN-12-09
    In plain words: Revoke an API key at once (server).
    @dependencies none
    Class RTM: US-TEN05-003 | ST-TEN05-003-BE-01 | C-TEN05-03 | A04 AC-SEC-TEN-12-08; A04 AC-SEC-TEN-12-09
    """

    def can_revoke(self):
        """
        @method KeyStatePolicy.can_revoke
        @story US-TEN05-003
        """
        # TODO: Only the allowed state change exists: Active to Revoked
        raise NotImplementedError

