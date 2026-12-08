"""
@file     libs/api_keys/policies/key_limit_policy.py
@module   Input handling
@description
  Create an API key and return the secret once (server).
  In plain words: Create an API key and return the secret once (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@lld-file docs/modules/TEN/lld/EPIC-TEN-05/LLD-EPIC-TEN-05-api-keys-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-05/pseudo-code/libs/api_keys/policies/key_limit_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN05-002
@subtask  ST-TEN05-002-BE-04
@contract C-TEN05-02
"""

class KeyLimitPolicy:
    """
    @class KeyLimitPolicy
    @story US-TEN05-002
    @subtask ST-TEN05-002-BE-04
    @contract C-TEN05-02
    @owasp A03 AC-SEC-TEN-12-10
    @owasp A04 AC-SEC-TEN-12-11
    In plain words: Create an API key and return the secret once (server).
    @dependencies none
    Class RTM: US-TEN05-002 | ST-TEN05-002-BE-04 | C-TEN05-02 | A03 AC-SEC-TEN-12-10; A04 AC-SEC-TEN-12-11
    """

    def check(self):
        """
        @method KeyLimitPolicy.check
        @story US-TEN05-002
        """
        # TODO: Limit not a whole number, below 1 or above the tenant's highest: refused naming the field
        raise NotImplementedError

