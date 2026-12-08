"""
@file     apps/admin_api/middleware/https_only_middleware.py
@module   Platform security
@description
  HttpsOnlyMiddleware dispatch. Same thin class for the console API (an app never imports another app, so the file is repeated; the rule is shared in libs/access).
  In plain words: HttpsOnlyMiddleware dispatch. Same thin class for the console API (an app never imports another app, so the file is repeated; the rule is shared in libs/access). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/apps/admin_api/middleware/https_only_middleware.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-009
@subtask  ST-API07-009-BE-04
"""

class HttpsOnlyMiddleware:
    """
    @class HttpsOnlyMiddleware
    @story US-API07-009
    @subtask ST-API07-009-BE-04
    @owasp A02 AC-SEC-API-07-17
    In plain words: HttpsOnlyMiddleware dispatch. Same thin class for the console API (an app never imports another app, so the file is repeated; the rule is shared in libs/access).
    @dependencies none
    Class RTM: US-API07-009 | ST-API07-009-BE-04 | no contract | A02 AC-SEC-API-07-17
    """

    def run(self):
        """
        @method HttpsOnlyMiddleware.run
        @story US-API07-009
        """
        # TODO: Plain HTTP is refused or redirected; secure transport to database, cache and outside calls
        raise NotImplementedError

