"""
@file     libs/recognition/repositories/vector_search/__init__.py
@module   Device API: recognition
@description
  The door of the vector search repository: the contract and the PostgreSQL class.
  In plain words: other code imports from here.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/recognition/repositories/vector_search/__init__.py
@lld-synced v0.1
@status   built
@story    US-API02-004
@subtask  ST-API02-004-BE-04
"""
from libs.recognition.repositories.vector_search.contract import Candidate, VectorSearchRepository
from libs.recognition.repositories.vector_search.database import DatabaseVectorSearchRepository

__all__ = ["Candidate", "DatabaseVectorSearchRepository", "VectorSearchRepository"]
