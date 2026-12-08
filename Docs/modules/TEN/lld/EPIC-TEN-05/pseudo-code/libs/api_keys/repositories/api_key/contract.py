"""
@file     libs/api_keys/repositories/api_key/contract.py
@module   Access control
@description
  List the tenant's API keys (server).
  In plain words: List the tenant's API keys (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@lld-file docs/modules/TEN/lld/EPIC-TEN-05/LLD-EPIC-TEN-05-api-keys-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-05/pseudo-code/libs/api_keys/repositories/api_key/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN05-001
@subtask  ST-TEN05-001-BE-04
@contract C-TEN05-01
"""

class ApiKeyRepository:
    """
    @class ApiKeyRepository
    @story US-TEN05-001
    @subtask ST-TEN05-001-BE-04
    @contract C-TEN05-01
    In plain words: List the tenant's API keys (server).
    @dependencies none
    Class RTM: US-TEN05-001 | ST-TEN05-001-BE-04 | C-TEN05-01
    """

    def list_for_tenant(self):
        """
        @method ApiKeyRepository.list_for_tenant
        @story US-TEN05-001
        """
        # TODO: steps of ApiKeyRepository.list_for_tenant as the LLD slice describes them
        raise NotImplementedError

    def get_for_tenant(self):
        """
        @method ApiKeyRepository.get_for_tenant
        @story US-TEN05-001
        """
        # TODO: steps of ApiKeyRepository.get_for_tenant as the LLD slice describes them
        raise NotImplementedError

    def find_by_key_id(self):
        """
        @method ApiKeyRepository.find_by_key_id
        @story US-TEN05-001
        """
        # TODO: steps of ApiKeyRepository.find_by_key_id as the LLD slice describes them
        raise NotImplementedError

    def add(self):
        """
        @method ApiKeyRepository.add
        @story US-TEN05-001
        """
        # TODO: steps of ApiKeyRepository.add as the LLD slice describes them
        raise NotImplementedError

    def count_active(self):
        """
        @method ApiKeyRepository.count_active
        @story US-TEN05-001
        """
        # TODO: steps of ApiKeyRepository.count_active as the LLD slice describes them
        raise NotImplementedError

    def name_exists(self):
        """
        @method ApiKeyRepository.name_exists
        @story US-TEN05-001
        """
        # TODO: steps of ApiKeyRepository.name_exists as the LLD slice describes them
        raise NotImplementedError

    def mark_revoked(self):
        """
        @method ApiKeyRepository.mark_revoked
        @story US-TEN05-001
        """
        # TODO: steps of ApiKeyRepository.mark_revoked as the LLD slice describes them
        raise NotImplementedError

    def touch_last_used(self):
        """
        @method ApiKeyRepository.touch_last_used
        @story US-TEN05-001
        """
        # TODO: steps of ApiKeyRepository.touch_last_used as the LLD slice describes them
        raise NotImplementedError

