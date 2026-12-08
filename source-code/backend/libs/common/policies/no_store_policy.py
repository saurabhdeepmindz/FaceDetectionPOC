"""
@file     libs/common/policies/no_store_policy.py
@module   Configuration and delivery
@description
  The no-store rule: every response says "do not store" except the health routes.
  In plain words: tells whether a path must carry `Cache-Control: no-store`.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/policies/no_store_policy.py
@lld-synced v0.1
@status   built
@story    US-SEC01-021
@subtask  ST-SEC01-021-BE-01
"""


class NoStorePolicy:
    """
    @class NoStorePolicy
    @story US-SEC01-021
    @subtask ST-SEC01-021-BE-01
    @owasp A02 AC-SEC-PLT-10
    In plain words: no-store on every response except the health routes.
    @dependencies none
    Class RTM: US-SEC01-021 | ST-SEC01-021-BE-01 | no contract | A02 AC-SEC-PLT-10
    """

    HEALTH_ROOT = "/health"

    def applies(self, path: str) -> bool:
        """
        @method NoStorePolicy.applies
        @story US-SEC01-021
        No-store on every response except health (`/health` and the routes below it).
        """
        clean = path.split("?", 1)[0].split("#", 1)[0]
        is_health = clean == self.HEALTH_ROOT or clean.startswith(self.HEALTH_ROOT + "/")
        return not is_health
