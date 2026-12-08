"""
@file     apps/recognition_api/utils/docs_page_util.py
@module   Platform security
@description
  Interactive reference page at /docs.
  In plain words: Interactive reference page at /docs. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-05/pseudo-code/apps/recognition_api/utils/docs_page_util.py
@lld-synced v0.1
@status   pseudo
@story    US-API05-010
@subtask  ST-API05-010-BE-01
@contract C-API05-10
"""

class DocsPageUtil:
    """
    @class DocsPageUtil
    @story US-API05-010
    @subtask ST-API05-010-BE-01
    @contract C-API05-10
    @owasp A05 AC-SEC-API-05-16
    In plain words: Interactive reference page at /docs.
    @dependencies ApiContractSettings
    Class RTM: US-API05-010 | ST-API05-010-BE-01 | C-API05-10 | A05 AC-SEC-API-05-16
    """

    def mount_docs(self):
        """
        @method DocsPageUtil.mount_docs
        @story US-API05-010
        """
        # TODO: step 1: `_enabled`: read `docs_mode` from `ApiContractSettings`: `on` (sandbox, staging), `key` (needs a key) or `off`. (uses `ApiContractSettings`)
        # TODO: step 2: Control (A05, AC-SEC-API-05-16): in production the page and `/openapi.json` are off or behind a key (decision of Appendix B 5); no debug route exists. (uses `ApiContractSettings`)
        # TODO: step 3: Serve the page assets from the locked package, not from a CDN. (uses `ApiContractSettings`)
        raise NotImplementedError

    def _enabled(self):
        """
        @method DocsPageUtil._enabled
        @story US-API05-010
        """
        # TODO: In production `/docs` and the OpenAPI description are off or behind a key; no debug route
        raise NotImplementedError

