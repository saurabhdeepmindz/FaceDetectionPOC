"""
@file     libs/accounts/services/session_cookie_service.py
@module   Session and credentials
@description
  returns HttpOnly, Secure, SameSite=Strict, path, max age for the access and refresh cookies.
  In plain words: returns HttpOnly, Secure, SameSite=Strict, path, max age for the access and refresh cookies. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/services/session_cookie_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-015
@subtask  ST-SEC01-015-BE-04
"""

class SessionCookieService:
    """
    @class SessionCookieService
    @story US-SEC01-015
    @subtask ST-SEC01-015-BE-04
    @owasp A07 AC-SEC-PLT-40
    In plain words: returns HttpOnly, Secure, SameSite=Strict, path, max age for the access and refresh cookies.
    @dependencies SecuritySettings
    Class RTM: US-SEC01-015 | ST-SEC01-015-BE-04 | no contract | A07 AC-SEC-PLT-40
    """

    def attributes(self, kind):
        """
        @method SessionCookieService.attributes
        @story US-SEC01-015
        """
        # TODO: step 1: HttpOnly, Secure, SameSite=Strict; `__Secure-` prefix; access cookie path `/admin/v1`, refresh cookie path `/admin/v1/auth/refresh` (uses `SecuritySettings`)
        raise NotImplementedError

