"""
@file     libs/presence_gate/errors/gate_model_unavailable_exception.py
@module   Device API: presence gate
@description
  The gate models cannot be used.
  In plain words: HTTP 503 SERVICE_UNAVAILABLE; never turned into a pass.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/errors/gate_model_unavailable_exception.py
@lld-synced v0.1
@status   built
@story    US-API04-002
@subtask  ST-API04-002-BE-01
@contract C-API04-02
"""

from libs.common import ServiceUnavailableException


class GateModelUnavailableException(ServiceUnavailableException):
    """
    @class GateModelUnavailableException
    @story US-API04-002
    @subtask ST-API04-002-BE-01
    @contract C-API04-02
    @owasp A08 AC-SEC-API-04-08
    In plain words: the standard 503; raised when a model fails or its checksum does not match (fail closed).
    @dependencies ServiceUnavailableException
    Class RTM: US-API04-002 | ST-API04-002-BE-01 | C-API04-02 | A08 AC-SEC-API-04-08
    """
