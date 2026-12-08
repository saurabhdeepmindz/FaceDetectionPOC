"""
@file     apps/recognition_api/dependencies/api_key_dependency.py
@module   Access control
@description
  Access control: guards on every route, public list and refuse when a check fails.
  In plain words: Access control: guards on every route, public list and refuse when a check fails. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/dependencies/api_key_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-001
@subtask  ST-SEC01-001-BE-08
"""

class ApiKeyDependency:
    """
    @class ApiKeyDependency
    @story US-SEC01-001
    @subtask ST-SEC01-001-BE-08
    In plain words: Access control: guards on every route, public list and refuse when a check fails.
    @dependencies none
    Class RTM: US-SEC01-001 | ST-SEC01-001-BE-08 | no contract
    """

    def __call__(self, request):
        """
        @method ApiKeyDependency.__call__
        @story US-SEC01-001
        """
        # TODO: steps of ApiKeyDependency.__call__ as the LLD slice describes them
        raise NotImplementedError

