"""
@file     libs/ml_runtime/errors/model_integrity_exception.py
@module   Configuration and delivery
@description
  Raised when a model file is not in the manifest or its checksum differs.
  In plain words: the signal that a model file was changed or is unknown, so it must not be loaded.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/ml_runtime/services/model_integrity_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-024
@subtask  ST-SEC01-024-BE-04
"""


class ModelIntegrityException(Exception):
    """
    @class ModelIntegrityException
    @story US-SEC01-024
    @subtask ST-SEC01-024-BE-04
    In plain words: a model file failed its checksum check; the message names the file only.
    @dependencies none
    Class RTM: US-SEC01-024 | ST-SEC01-024-BE-04 | no contract
    """
