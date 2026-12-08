"""
@file     apps/recognition_api/dependencies/idempotency_dependency.py
@module   Input handling
@description
  Input handling: repeat has no second effect; failed multi-step actions are undone.
  In plain words: Input handling: repeat has no second effect; failed multi-step actions are undone. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/dependencies/idempotency_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-010
@subtask  ST-SEC01-010-BE-04
"""

class IdempotencyDependency:
    """
    @class IdempotencyDependency
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-04
    In plain words: Input handling: repeat has no second effect; failed multi-step actions are undone.
    @dependencies none
    Class RTM: US-SEC01-010 | ST-SEC01-010-BE-04 | no contract
    """

    def __call__(self, request, scope):
        """
        @method IdempotencyDependency.__call__
        @story US-SEC01-010
        """
        # TODO: steps of IdempotencyDependency.__call__ as the LLD slice describes them
        raise NotImplementedError

