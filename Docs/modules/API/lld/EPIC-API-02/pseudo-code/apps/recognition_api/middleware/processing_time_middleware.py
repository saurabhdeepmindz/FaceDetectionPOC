"""
@file     apps/recognition_api/middleware/processing_time_middleware.py
@module   Audit and logging
@description
  Integrator developer gets a request ID, timing, rate-limit headers and a reason for every refusal.
  In plain words: Integrator developer gets a request ID, timing, rate-limit headers and a reason for every refusal. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/apps/recognition_api/middleware/processing_time_middleware.py
@lld-synced v0.1
@status   pseudo
@story    US-API02-007
@subtask  ST-API02-007-BE-01
@contract C-API02-01, C-API02-02
"""

class ProcessingTimeMiddleware:
    """
    @class ProcessingTimeMiddleware
    @story US-API02-007
    @subtask ST-API02-007-BE-01
    @contract C-API02-01, C-API02-02
    In plain words: Integrator developer gets a request ID, timing, rate-limit headers and a reason for every refusal.
    @dependencies none
    Class RTM: US-API02-007 | ST-API02-007-BE-01 | C-API02-01, C-API02-02
    """

    def dispatch(self):
        """
        @method ProcessingTimeMiddleware.dispatch
        @story US-API02-007
        """
        # TODO: steps of ProcessingTimeMiddleware.dispatch as the LLD slice describes them
        raise NotImplementedError

