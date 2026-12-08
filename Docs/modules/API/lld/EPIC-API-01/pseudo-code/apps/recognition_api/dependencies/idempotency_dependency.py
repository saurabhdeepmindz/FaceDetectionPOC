"""
@file     apps/recognition_api/dependencies/idempotency_dependency.py
@module   Audit and logging
@description
  Integrator developer can retry an enrolment safely.
  In plain words: Integrator developer can retry an enrolment safely. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/apps/recognition_api/dependencies/idempotency_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-API01-006
@subtask  ST-API01-006-BE-01
@contract C-API01-01
"""

class idempotency_dependency:
    """
    @class idempotency_dependency
    @story US-API01-006
    @subtask ST-API01-006-BE-01
    @contract C-API01-01
    In plain words: Integrator developer can retry an enrolment safely.
    @dependencies none
    Class RTM: US-API01-006 | ST-API01-006-BE-01 | C-API01-01
    """

    def require_idempotency(self):
        """
        @method idempotency_dependency.require_idempotency
        @story US-API01-006
        """
        # TODO: steps of idempotency_dependency.require_idempotency as the LLD slice describes them
        raise NotImplementedError

    def complete_idempotency(self):
        """
        @method idempotency_dependency.complete_idempotency
        @story US-API01-006
        """
        # TODO: steps of idempotency_dependency.complete_idempotency as the LLD slice describes them
        raise NotImplementedError

