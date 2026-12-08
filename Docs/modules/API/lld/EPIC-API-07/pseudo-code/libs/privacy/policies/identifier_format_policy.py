"""
@file     libs/privacy/policies/identifier_format_policy.py
@module   Access control
@description
  check_group_id. Suggested rule: 1 to 64 characters; -; ..
  In plain words: check_group_id. Suggested rule: 1 to 64 characters; -; .. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/libs/privacy/policies/identifier_format_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-001
@subtask  ST-API07-001-BE-06
@contract C-API07-01
"""

class IdentifierFormatPolicy:
    """
    @class IdentifierFormatPolicy
    @story US-API07-001
    @subtask ST-API07-001-BE-06
    @contract C-API07-01
    In plain words: check_group_id. Suggested rule: 1 to 64 characters; -; ..
    @dependencies none
    Class RTM: US-API07-001 | ST-API07-001-BE-06 | C-API07-01
    """

    def check_external_user_id(self):
        """
        @method IdentifierFormatPolicy.check_external_user_id
        @story US-API07-001
        """
        # TODO: steps of IdentifierFormatPolicy.check_external_user_id as the LLD slice describes them
        raise NotImplementedError

    def letters(self):
        """
        @method IdentifierFormatPolicy.letters
        @story US-API07-001
        """
        # TODO: steps of IdentifierFormatPolicy.letters as the LLD slice describes them
        raise NotImplementedError

    def digits(self):
        """
        @method IdentifierFormatPolicy.digits
        @story US-API07-001
        """
        # TODO: steps of IdentifierFormatPolicy.digits as the LLD slice describes them
        raise NotImplementedError

    def _(self):
        """
        @method IdentifierFormatPolicy._
        @story US-API07-001
        """
        # TODO: steps of IdentifierFormatPolicy._ as the LLD slice describes them
        raise NotImplementedError

