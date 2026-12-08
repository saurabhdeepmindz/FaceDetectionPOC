"""
@file     libs/common/models/principal_model.py
@module   Access control
@description
  Access control: guards on every route, public list and refuse when a check fails.
  In plain words: Access control: guards on every route, public list and refuse when a check fails. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/models/principal_model.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-001
@subtask  ST-SEC01-001-BE-01
"""

class Principal:
    """
    @class Principal
    @story US-SEC01-001
    @subtask ST-SEC01-001-BE-01
    In plain words: Access control: guards on every route, public list and refuse when a check fails.
    @dependencies none
    Class RTM: US-SEC01-001 | ST-SEC01-001-BE-01 | no contract
    """

    def is_key(self):
        """
        @method Principal.is_key
        @story US-SEC01-001
        """
        # TODO: steps of Principal.is_key as the LLD slice describes them
        raise NotImplementedError

    def is_user(self):
        """
        @method Principal.is_user
        @story US-SEC01-001
        """
        # TODO: steps of Principal.is_user as the LLD slice describes them
        raise NotImplementedError

    def has_scope(self, name):
        """
        @method Principal.has_scope
        @story US-SEC01-001
        """
        # TODO: steps of Principal.has_scope as the LLD slice describes them
        raise NotImplementedError

