"""
@file     libs/api_keys/policies/key_name_policy.py
@module   Input handling
@description
  Create an API key and return the secret once (server).
  In plain words: Create an API key and return the secret once (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@lld-file docs/modules/TEN/lld/EPIC-TEN-05/LLD-EPIC-TEN-05-api-keys-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-05/pseudo-code/libs/api_keys/policies/key_name_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN05-002
@subtask  ST-TEN05-002-BE-03
@contract C-TEN05-02
"""

class KeyNamePolicy:
    """
    @class KeyNamePolicy
    @story US-TEN05-002
    @subtask ST-TEN05-002-BE-03
    @contract C-TEN05-02
    @owasp A03 AC-SEC-TEN-12-10
    In plain words: Create an API key and return the secret once (server).
    @dependencies none
    Class RTM: US-TEN05-002 | ST-TEN05-002-BE-03 | C-TEN05-02 | A03 AC-SEC-TEN-12-10
    """

    def validate(self):
        """
        @method KeyNamePolicy.validate
        @story US-TEN05-002
        """
        # TODO: Name too long, with markup or hostile text, or already used: refused naming the field, no key made
        raise NotImplementedError

