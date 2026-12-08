"""
@file     libs/recognition/repositories/vector_search/contract.py
@module   Input handling
@description
  Integrator developer gets a fast search that stays inside the tenant and group.
  In plain words: Integrator developer gets a fast search that stays inside the tenant and group. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/recognition/repositories/vector_search/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-API02-004
@subtask  ST-API02-004-BE-02
@contract C-API02-02
"""

class VectorSearchRepository:
    """
    @class VectorSearchRepository
    @story US-API02-004
    @subtask ST-API02-004-BE-02
    @contract C-API02-02
    In plain words: Integrator developer gets a fast search that stays inside the tenant and group.
    @dependencies none
    Class RTM: US-API02-004 | ST-API02-004-BE-02 | C-API02-02
    """

    def nearest(self):
        """
        @method VectorSearchRepository.nearest
        @story US-API02-004
        """
        # TODO: steps of VectorSearchRepository.nearest as the LLD slice describes them
        raise NotImplementedError

    def similarity_to_employee(self):
        """
        @method VectorSearchRepository.similarity_to_employee
        @story US-API02-004
        """
        # TODO: steps of VectorSearchRepository.similarity_to_employee as the LLD slice describes them
        raise NotImplementedError

