"""
@file     config/security_settings.py
@module   Configuration and delivery
@description
  typed settings (profile, TLS modes, CORS list, timings, limits, retention); no default secret;  lists names only.
  In plain words: typed settings (profile, TLS modes, CORS list, timings, limits, retention); no default secret;  lists names only. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/config/security_settings.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-020, US-SEC01-022
@subtask  ST-SEC01-020-BE-01
"""

class SecuritySettings:
    """
    @class SecuritySettings
    @story US-SEC01-020, US-SEC01-022
    @subtask ST-SEC01-020-BE-01
    @owasp A05 AC-SEC-PLT-29
    In plain words: typed settings (profile, TLS modes, CORS list, timings, limits, retention); no default secret;  lists names only.
    @dependencies none
    Class RTM: US-SEC01-020, US-SEC01-022 | ST-SEC01-020-BE-01 | no contract | A05 AC-SEC-PLT-29
    """

    def from_environment(self):
        """
        @method SecuritySettings.from_environment
        @story US-SEC01-020, US-SEC01-022
        """
        # TODO: step 1: Read typed values from the environment only (rule B12); no default secret, no default password; CORS origins are a list, never `*` (uses pydantic-settings)
        raise NotImplementedError

