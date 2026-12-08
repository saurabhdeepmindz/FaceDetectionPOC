"""
@file     libs/presence_gate/errors/multiple_foreground_faces_exception.py
@module   Device API: presence gate
@description
  Two faces are nearly the same size.
  In plain words: HTTP 422, code MULTIPLE_FOREGROUND_FACES, fixed message and hint, the figures kept.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/errors/multiple_foreground_faces_exception.py
@lld-synced v0.1
@status   built
@story    US-API04-001
@subtask  ST-API04-001-BE-10
@contract C-API04-01
"""

from libs.presence_gate.errors.gate_refusal_exception import GateRefusalException


class MultipleForegroundFacesException(GateRefusalException):
    """
    @class MultipleForegroundFacesException
    @story US-API04-001
    @subtask ST-API04-001-BE-10
    @contract C-API04-01
    In plain words: the refusal with the code MULTIPLE_FOREGROUND_FACES.
    @dependencies GateRefusalException
    Class RTM: US-API04-001 | ST-API04-001-BE-10 | C-API04-01
    """

    code = "MULTIPLE_FOREGROUND_FACES"
