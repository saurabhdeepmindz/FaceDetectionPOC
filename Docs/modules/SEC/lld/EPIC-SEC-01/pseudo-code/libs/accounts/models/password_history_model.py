"""
@file     libs/accounts/models/password_history_model.py
@module   Session and credentials
@description
  table.
  In plain words: table. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/models/password_history_model.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-06
"""

class PasswordHistoryModel:
    """
    @class PasswordHistoryModel
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-06
    In plain words: part of table.
    @dependencies none
    Class RTM: US-SEC01-014 | ST-SEC01-014-BE-06 | no contract
    """

    def last_hashes(self, user_id, count):
        """
        @method PasswordHistoryModel.last_hashes
        @story US-SEC01-014
        """
        # TODO: steps of PasswordHistoryModel.last_hashes as the LLD slice describes them
        raise NotImplementedError

    def add(self, user_id, hash):
        """
        @method PasswordHistoryModel.add
        @story US-SEC01-014
        """
        # TODO: steps of PasswordHistoryModel.add as the LLD slice describes them
        raise NotImplementedError

class PasswordHistoryRepository:
    """
    @class PasswordHistoryRepository
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-06
    In plain words: part of table.
    @dependencies none
    Class RTM: US-SEC01-014 | ST-SEC01-014-BE-06 | no contract
    """

    def run(self):
        """
        @method PasswordHistoryRepository.run
        @story US-SEC01-014
        """
        # TODO: steps of PasswordHistoryRepository.run as the LLD slice describes them
        raise NotImplementedError

