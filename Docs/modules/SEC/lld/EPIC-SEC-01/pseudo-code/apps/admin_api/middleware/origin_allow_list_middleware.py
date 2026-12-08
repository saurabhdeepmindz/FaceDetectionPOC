"""
@file     apps/admin_api/middleware/origin_allow_list_middleware.py
@module   Configuration and delivery
@description
  refuses an  not on the list; refuses an unsafe method without the console header (second defence against cross-site requests).
  In plain words: refuses an  not on the list; refuses an unsafe method without the console header (second defence against cross-site requests). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/admin_api/middleware/origin_allow_list_middleware.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-021, US-SEC01-015
@subtask  ST-SEC01-021-BE-03
"""

class OriginAllowListMiddleware:
    """
    @class OriginAllowListMiddleware
    @story US-SEC01-021, US-SEC01-015
    @subtask ST-SEC01-021-BE-03
    @owasp A05 AC-SEC-PLT-26
    In plain words: refuses an  not on the list; refuses an unsafe method without the console header (second defence against cross-site requests).
    @dependencies SecuritySettings
    Class RTM: US-SEC01-021, US-SEC01-015 | ST-SEC01-021-BE-03 | no contract | A05 AC-SEC-PLT-26
    """

    def __call__(self, scope, receive, send):
        """
        @method OriginAllowListMiddleware.__call__
        @story US-SEC01-021, US-SEC01-015
        """
        # TODO: step 1: Refuse an `Origin` not on the list; refuse an unsafe method with a cookie and no `X-FDAPI-Console` header (uses `SecuritySettings`)
        raise NotImplementedError

