"""
@file     libs/recognition/__init__.py
@module   recognition
@description
  The public door of the recognition library.
  In plain words: other code imports only from here.
@author   Project team
@version  0.2.0
@since    2026-12-05
@status   built
"""
from libs.recognition.errors.user_not_enrolled_exception import UserNotEnrolledException
from libs.recognition.policies.search_mode_policy import SearchModePolicy
from libs.recognition.repositories.vector_search import (
           Candidate,
           DatabaseVectorSearchRepository,
           VectorSearchRepository,
)
from libs.recognition.services.decision_service import DEFAULT_SITE_THRESHOLD, Decision, DecisionService
from libs.recognition.services.duplicate_face_service import DuplicateFaceService
from libs.recognition.services.group_size_service import GroupSizeService
from libs.recognition.services.identify_service import IdentifyResult, IdentifyService
from libs.recognition.services.verify_service import VerifyResult, VerifyService

__all__ = [
           'DEFAULT_SITE_THRESHOLD',
           'Candidate',
           'DatabaseVectorSearchRepository',
           'Decision',
           'DecisionService',
           'DuplicateFaceService',
           'GroupSizeService',
           'IdentifyResult',
           'IdentifyService',
           'SearchModePolicy',
           'UserNotEnrolledException',
           'VectorSearchRepository',
           'VerifyResult',
           'VerifyService',
]
