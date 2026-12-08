"""
@file     libs/recognition/repositories/vector_search/database.py
@module   Input handling
@description
  Integrator developer gets a fast search that stays inside the tenant and group.
  In plain words: Integrator developer gets a fast search that stays inside the tenant and group. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/recognition/repositories/vector_search/database.py
@lld-synced v0.1
@status   pseudo
@story    US-API02-004
@subtask  ST-API02-004-BE-03
@contract C-API02-02
"""

class DatabaseVectorSearchRepository:
    """
    @class DatabaseVectorSearchRepository
    @story US-API02-004
    @subtask ST-API02-004-BE-03
    @contract C-API02-02
    @owasp A01 AC-SEC-API-02-20
    In plain words: Integrator developer gets a fast search that stays inside the tenant and group.
    @dependencies none
    Class RTM: US-API02-004 | ST-API02-004-BE-03 | C-API02-02 | A01 AC-SEC-API-02-20
    """

    def nearest(self):
        """
        @method DatabaseVectorSearchRepository.nearest
        @story US-API02-004
        """
        # TODO: The search is filtered by tenant, group and active status, and row-level security returns only that tenant's faces even if the filter is forgotten
        raise NotImplementedError

    def similarity_to_employee(self):
        """
        @method DatabaseVectorSearchRepository.similarity_to_employee
        @story US-API02-004
        """
        # TODO: The search is filtered by tenant, group and active status, and row-level security returns only that tenant's faces even if the filter is forgotten
        raise NotImplementedError

    def _set_search_options(self):
        """
        @method DatabaseVectorSearchRepository._set_search_options
        @story US-API02-004
        """
        # TODO: The search is filtered by tenant, group and active status, and row-level security returns only that tenant's faces even if the filter is forgotten
        raise NotImplementedError

class DatabaseVectorSearchRepository:
    """
    @class DatabaseVectorSearchRepository
    @story US-API02-005
    @subtask ST-API02-005-BE-01
    @contract C-API02-02
    @owasp A01 AC-SEC-API-02-20
    In plain words: Integrator developer is sure a deactivated employee is never recognised.
    @dependencies none
    Class RTM: US-API02-005 | ST-API02-005-BE-01 | C-API02-02 | A01 AC-SEC-API-02-20
    """

    def nearest(self):
        """
        @method DatabaseVectorSearchRepository.nearest
        @story US-API02-005
        """
        # TODO: The search is filtered by tenant, group and active status, and row-level security returns only that tenant's faces even if the filter is forgotten
        raise NotImplementedError

