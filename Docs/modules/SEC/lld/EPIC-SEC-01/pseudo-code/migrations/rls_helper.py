"""
@file     migrations/rls_helper.py
@module   Access control
@description
  switches row-level security on and adds the  policy (every epic's migration calls it).
  In plain words: switches row-level security on and adds the  policy (every epic's migration calls it). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/migrations/rls_helper.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-07
"""

class RlsHelper:
    """
    @class RlsHelper
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-07
    @owasp A01 AC-SEC-PLT-02
    In plain words: switches row-level security on and adds the  policy (every epic's migration calls it).
    @dependencies none
    Class RTM: US-SEC01-002 | ST-SEC01-002-BE-07 | no contract | A01 AC-SEC-PLT-02
    """

    def enable_for_table(self, op, table):
        """
        @method RlsHelper.enable_for_table
        @story US-SEC01-002
        """
        # TODO: Row-level security is the second lock under the repository filter
        raise NotImplementedError

