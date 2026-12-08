"""
@file     libs/presence_gate/errors/face_off_center_exception.py
@module   Device API: presence gate
@description
  The face centre is outside the centre zone.
  In plain words: HTTP 422, code FACE_OFF_CENTER, fixed message and hint, the figures kept.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/errors/face_off_center_exception.py
@lld-synced v0.1
@status   built
@story    US-API04-001
@subtask  ST-API04-001-BE-06
@contract C-API04-01
"""

from libs.presence_gate.errors.gate_refusal_exception import GateRefusalException


class FaceOffCenterException(GateRefusalException):
    """
    @class FaceOffCenterException
    @story US-API04-001
    @subtask ST-API04-001-BE-06
    @contract C-API04-01
    In plain words: the refusal with the code FACE_OFF_CENTER.
    @dependencies GateRefusalException
    Class RTM: US-API04-001 | ST-API04-001-BE-06 | C-API04-01
    """

    code = "FACE_OFF_CENTER"
