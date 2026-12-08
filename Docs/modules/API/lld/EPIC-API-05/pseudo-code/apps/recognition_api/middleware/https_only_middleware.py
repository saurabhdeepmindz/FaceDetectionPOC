"""
@file     apps/recognition_api/middleware/https_only_middleware.py
@module   Configuration and delivery
@description
  Rate limit headers and HTTPS-only rule.
  In plain words: Rate limit headers and HTTPS-only rule. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-05/pseudo-code/apps/recognition_api/middleware/https_only_middleware.py
@lld-synced v0.1
@status   pseudo
@story    US-API05-005
@subtask  ST-API05-005-BE-03
@contract C-API05-05
"""

class HttpsOnlyMiddleware:
    """
    @class HttpsOnlyMiddleware
    @story US-API05-005
    @subtask ST-API05-005-BE-03
    @contract C-API05-05
    @owasp A02 AC-SEC-API-05-10
    In plain words: Rate limit headers and HTTPS-only rule.
    @dependencies ApiContractSettings
    Class RTM: US-API05-005 | ST-API05-005-BE-03 | C-API05-05 | A02 AC-SEC-API-05-10
    """

    def dispatch(self):
        """
        @method HttpsOnlyMiddleware.dispatch
        @story US-API05-005
        """
        # TODO: step 1: `_is_secure`: the request is secure when the scheme is https or when `X-Forwarded-Proto` is https from a trusted proxy address listed in `ApiContractSettings` (TLS ends at the proxy). (uses `ApiContractSettings`)
        # TODO: step 2: Control (A02, AC-SEC-API-05-10): a plain request in the production profile is refused (suggested: 403 `FORBIDDEN`, no redirect, so a secret is never sent twice; a 308 redirect in other profiles). (uses `ApiContractSettings`)
        # TODO: step 3: Add `Cache-Control: no-store` to every reply on the paths of `no_store_prefixes` (default `/v1/api-keys`), where a key secret may be shown once. (uses `ApiContractSettings`)
        raise NotImplementedError

    def _is_secure(self):
        """
        @method HttpsOnlyMiddleware._is_secure
        @story US-API05-005
        """
        # TODO: Plain HTTP is refused; replies that carry a key secret are marked not to be stored
        raise NotImplementedError

