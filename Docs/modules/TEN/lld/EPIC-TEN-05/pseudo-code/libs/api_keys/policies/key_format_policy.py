"""
@file     libs/api_keys/policies/key_format_policy.py
@module   Input handling
@description
  Create an API key and return the secret once (server).
  In plain words: Create an API key and return the secret once (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@lld-file docs/modules/TEN/lld/EPIC-TEN-05/LLD-EPIC-TEN-05-api-keys-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-05/pseudo-code/libs/api_keys/policies/key_format_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN05-002
@subtask  ST-TEN05-002-BE-01
@contract C-TEN05-02
"""

class KeyFormatPolicy:
    """
    @class KeyFormatPolicy
    @story US-TEN05-002
    @subtask ST-TEN05-002-BE-01
    @contract C-TEN05-02
    In plain words: Create an API key and return the secret once (server).
    @dependencies none
    Class RTM: US-TEN05-002 | ST-TEN05-002-BE-01 | C-TEN05-02
    """

    def new_key_id(self):
        """
        @method KeyFormatPolicy.new_key_id
        @story US-TEN05-002
        """
        # TODO: steps of KeyFormatPolicy.new_key_id as the LLD slice describes them
        raise NotImplementedError

    def compose(self):
        """
        @method KeyFormatPolicy.compose
        @story US-TEN05-002
        """
        # TODO: steps of KeyFormatPolicy.compose as the LLD slice describes them
        raise NotImplementedError

    def split(self):
        """
        @method KeyFormatPolicy.split
        @story US-TEN05-002
        """
        # TODO: steps of KeyFormatPolicy.split as the LLD slice describes them
        raise NotImplementedError

