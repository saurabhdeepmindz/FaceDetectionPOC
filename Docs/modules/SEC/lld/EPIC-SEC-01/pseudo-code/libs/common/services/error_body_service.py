"""
@file     libs/common/services/error_body_service.py
@module   Error handling
@description
  maps unknown errors to a generic body.
  In plain words: maps unknown errors to a generic body. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/error_body_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-026
@subtask  ST-SEC01-026-BE-03
@contract C-SEC01-01
"""

class ErrorBodyService:
    """
    @class ErrorBodyService
    @story US-SEC01-026
    @subtask ST-SEC01-026-BE-03
    @contract C-SEC01-01
    @owasp A05 AC-SEC-PLT-28
    In plain words: maps unknown errors to a generic body.
    @dependencies none
    Class RTM: US-SEC01-026 | ST-SEC01-026-BE-03 | C-SEC01-01 | A05 AC-SEC-PLT-28
    """

    def run(self):
        """
        @method ErrorBodyService.run
        @story US-SEC01-026
        """
        # TODO: One standard failure body, no stack, query, path or library name
        raise NotImplementedError

