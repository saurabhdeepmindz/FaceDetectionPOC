"""
@file     libs/presence_gate/errors/roaming_too_far_exception.py
@module   Device API: presence gate
@description
  The largest face is below the height limit.
  In plain words: HTTP 422, code ROAMING_TOO_FAR, fixed message and hint, the figures kept.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/errors/roaming_too_far_exception.py
@lld-synced v0.1
@status   built
@story    US-API04-001
@subtask  ST-API04-001-BE-05
@contract C-API04-01
"""

from libs.presence_gate.errors.gate_refusal_exception import GateRefusalException


class RoamingTooFarException(GateRefusalException):
    """
    @class RoamingTooFarException
    @story US-API04-001
    @subtask ST-API04-001-BE-05
    @contract C-API04-01
    In plain words: the refusal with the code ROAMING_TOO_FAR.
    @dependencies GateRefusalException
    Class RTM: US-API04-001 | ST-API04-001-BE-05 | C-API04-01
    """

    code = "ROAMING_TOO_FAR"
