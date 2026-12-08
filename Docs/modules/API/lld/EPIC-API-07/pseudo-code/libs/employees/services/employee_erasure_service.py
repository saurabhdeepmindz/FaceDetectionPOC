"""
@file     libs/employees/services/employee_erasure_service.py
@module   Session and credentials
@description
  _drop_cache_entry. Removes face_templates rows; the employees row and the cache entry in the caller's transaction. The index entry goes with the row (HNSW). Cache key: CacheKeyService.build_key (EPIC-API-08, stand-in below).
  In plain words: _drop_cache_entry. Removes face_templates rows; the employees row and the cache entry in the caller's transaction. The index entry goes with the row (HNSW). Cache key: CacheKeyService.build_key (EPIC-API-08, stand-in below). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/libs/employees/services/employee_erasure_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-003
@subtask  ST-API07-003-BE-05
@contract C-API07-03
"""

class EmployeeErasureService:
    """
    @class EmployeeErasureService
    @story US-API07-003
    @subtask ST-API07-003-BE-05
    @contract C-API07-03
    @owasp A02 AC-SEC-API-07-08
    In plain words: _drop_cache_entry. Removes face_templates rows; the employees row and the cache entry in the caller's transaction. The index entry goes with the row (HNSW). Cache key: CacheKeyService.build_key (EPIC-API-08, stand-in below).
    @dependencies none
    Class RTM: US-API07-003 | ST-API07-003-BE-05 | C-API07-03 | A02 AC-SEC-API-07-08
    """

    def find_for_erasure(self):
        """
        @method EmployeeErasureService.find_for_erasure
        @story US-API07-003
        """
        # TODO: Deletion leaves no template or key in live store, index or cache; backups expire in 7 days
        raise NotImplementedError

    def remove_all(self):
        """
        @method EmployeeErasureService.remove_all
        @story US-API07-003
        """
        # TODO: Deletion leaves no template or key in live store, index or cache; backups expire in 7 days
        raise NotImplementedError

