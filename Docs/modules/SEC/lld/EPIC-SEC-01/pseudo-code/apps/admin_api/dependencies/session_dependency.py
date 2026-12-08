"""
@file     apps/admin_api/dependencies/session_dependency.py
@module   Access control
@description
  reads the session cookie, calls.
  In plain words: reads the session cookie, calls. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/admin_api/dependencies/session_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-001, US-SEC01-015
@subtask  ST-SEC01-001-BE-09
"""

class SessionDependency:
    """
    @class SessionDependency
    @story US-SEC01-001, US-SEC01-015
    @subtask ST-SEC01-001-BE-09
    In plain words: reads the session cookie, calls.
    @dependencies none
    Class RTM: US-SEC01-001, US-SEC01-015 | ST-SEC01-001-BE-09 | no contract
    """

    def __call__(self, request):
        """
        @method SessionDependency.__call__
        @story US-SEC01-001, US-SEC01-015
        """
        # TODO: steps of SessionDependency.__call__ as the LLD slice describes them
        raise NotImplementedError

