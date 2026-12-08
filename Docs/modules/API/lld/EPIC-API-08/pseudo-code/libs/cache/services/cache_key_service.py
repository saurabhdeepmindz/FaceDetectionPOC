"""
@file     libs/cache/services/cache_key_service.py
@module   Session and credentials
@description
  assert_prefixed. build_key(tenant, name) returns <tenant>:<name>; refuses an empty tenant or a name that holds the separator.
  In plain words: assert_prefixed. build_key(tenant, name) returns <tenant>:<name>; refuses an empty tenant or a name that holds the separator. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/libs/cache/services/cache_key_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-003
@subtask  ST-API08-003-BE-01
@contract C-API08-04
"""

class CacheKeyService:
    """
    @class CacheKeyService
    @story US-API08-003
    @subtask ST-API08-003-BE-01
    @contract C-API08-04
    @owasp A01 AC-SEC-API-08-03
    In plain words: assert_prefixed. build_key(tenant, name) returns <tenant>:<name>; refuses an empty tenant or a name that holds the separator.
    @dependencies none
    Class RTM: US-API08-003 | ST-API08-003-BE-01 | C-API08-04 | A01 AC-SEC-API-08-03
    """

    def build_key(self):
        """
        @method CacheKeyService.build_key
        @story US-API08-003
        """
        # TODO: Cache keys and object paths start with the tenant; tenant A cannot read tenant B's entry
        raise NotImplementedError

    def build_object_path(self):
        """
        @method CacheKeyService.build_object_path
        @story US-API08-003
        """
        # TODO: Cache keys and object paths start with the tenant; tenant A cannot read tenant B's entry
        raise NotImplementedError

