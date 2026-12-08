"""
@file     apps/recognition_api/middleware/body_size_middleware.py
@module   Input handling
@description
  answers 413 over the cap.
  In plain words: answers 413 over the cap. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/middleware/body_size_middleware.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-011
@subtask  ST-SEC01-011-BE-02
"""

class BodySizeMiddleware:
    """
    @class BodySizeMiddleware
    @story US-SEC01-011
    @subtask ST-SEC01-011-BE-02
    In plain words: answers 413 over the cap.
    @dependencies none
    Class RTM: US-SEC01-011 | ST-SEC01-011-BE-02 | no contract
    """

    def __call__(self, scope, receive, send):
        """
        @method BodySizeMiddleware.__call__
        @story US-SEC01-011
        """
        # TODO: steps of BodySizeMiddleware.__call__ as the LLD slice describes them
        raise NotImplementedError

