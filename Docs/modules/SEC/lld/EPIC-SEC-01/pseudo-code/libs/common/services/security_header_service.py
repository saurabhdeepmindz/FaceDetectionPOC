"""
@file     libs/common/services/security_header_service.py
@module   Configuration and delivery
@description
  the header set of section 6.5;  (every route except health).
  In plain words: the header set of section 6.5;  (every route except health). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/security_header_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-021
@subtask  ST-SEC01-021-BE-01
"""

class SecurityHeaderService:
    """
    @class SecurityHeaderService
    @story US-SEC01-021
    @subtask ST-SEC01-021-BE-01
    @owasp A05 AC-SEC-PLT-25
    In plain words: the header set of section 6.5;  (every route except health).
    @dependencies none
    Class RTM: US-SEC01-021 | ST-SEC01-021-BE-01 | no contract | A05 AC-SEC-PLT-25
    """

    def headers_for(self, kind):
        """
        @method SecurityHeaderService.headers_for
        @story US-SEC01-021
        """
        # TODO: The project header set is added to every response
        raise NotImplementedError

