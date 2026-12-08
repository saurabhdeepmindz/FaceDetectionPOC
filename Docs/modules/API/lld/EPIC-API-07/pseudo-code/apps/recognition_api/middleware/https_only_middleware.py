"""
@file     apps/recognition_api/middleware/https_only_middleware.py
@module   Platform security
@description
  HttpsOnlyMiddleware dispatch. Thin: one call to TransportPolicy.check_request.
  In plain words: HttpsOnlyMiddleware dispatch. Thin: one call to TransportPolicy.check_request. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/apps/recognition_api/middleware/https_only_middleware.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-009
@subtask  ST-API07-009-BE-03
"""

class HttpsOnlyMiddleware:
    """
    @class HttpsOnlyMiddleware
    @story US-API07-009
    @subtask ST-API07-009-BE-03
    @owasp A02 AC-SEC-API-07-17
    In plain words: HttpsOnlyMiddleware dispatch. Thin: one call to TransportPolicy.check_request.
    @dependencies none
    Class RTM: US-API07-009 | ST-API07-009-BE-03 | no contract | A02 AC-SEC-API-07-17
    """

    def run(self):
        """
        @method HttpsOnlyMiddleware.run
        @story US-API07-009
        """
        # TODO: Plain HTTP is refused or redirected; secure transport to database, cache and outside calls
        raise NotImplementedError

