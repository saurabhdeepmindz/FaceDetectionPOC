"""
@file     libs/common/services/transport_guard_service.py
@module   Configuration and delivery
@description
  Configuration and delivery: encrypted transport and storage.
  In plain words: Configuration and delivery: encrypted transport and storage. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/transport_guard_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-020
@subtask  ST-SEC01-020-BE-02
"""

class TransportGuardService:
    """
    @class TransportGuardService
    @story US-SEC01-020
    @subtask ST-SEC01-020-BE-02
    @owasp A02 AC-SEC-PLT-05
    In plain words: Configuration and delivery: encrypted transport and storage.
    @dependencies SecuritySettings
    Class RTM: US-SEC01-020 | ST-SEC01-020-BE-02 | no contract | A02 AC-SEC-PLT-05
    """

    def is_secure(self, scope, trusted_proxies):
        """
        @method TransportGuardService.is_secure
        @story US-SEC01-020
        """
        # TODO: step 1: Trust `X-Forwarded-Proto` only from the listed proxies; in production a plain request is redirected (GET) or refused (other methods) (uses `SecuritySettings`)
        raise NotImplementedError

    def redirect_target(self, url):
        """
        @method TransportGuardService.redirect_target
        @story US-SEC01-020
        """
        # TODO: Plain HTTP is redirected or refused; secure link settings for database, cache and outside calls
        raise NotImplementedError

