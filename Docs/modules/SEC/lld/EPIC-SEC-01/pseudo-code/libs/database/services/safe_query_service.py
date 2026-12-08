"""
@file     libs/database/services/safe_query_service.py
@module   Input handling
@description
  escapes  and.
  In plain words: escapes  and. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/database/services/safe_query_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-006
@subtask  ST-SEC01-006-BE-01
"""

class SafeQueryService:
    """
    @class SafeQueryService
    @story US-SEC01-006
    @subtask ST-SEC01-006-BE-01
    @owasp A03 AC-SEC-PLT-13
    In plain words: escapes  and.
    @dependencies ListQueryModel
    Class RTM: US-SEC01-006 | ST-SEC01-006-BE-01 | no contract | A03 AC-SEC-PLT-13
    """

    def like_pattern(self, text):
        """
        @method SafeQueryService.like_pattern
        @story US-SEC01-006
        """
        # TODO: step 1: Escape `%`, `_` and the escape character; sort column comes from the allowed map, never from text (uses `ListQueryModel`)
        raise NotImplementedError

    def order_by(self, statement, model, sort, allowed):
        """
        @method SafeQueryService.order_by
        @story US-SEC01-006
        """
        # TODO: Parameterised queries only; search text escaped
        raise NotImplementedError

