"""
@file     libs/queues/services/job_names_service.py
@module   Input handling
@description
  (JSON only, schema from a fixed registry, ).
  In plain words: (JSON only, schema from a fixed registry, ). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/queues/services/job_names_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-012
@subtask  ST-SEC01-012-BE-01
"""

class JobNamesService:
    """
    @class JobNamesService
    @story US-SEC01-012
    @subtask ST-SEC01-012-BE-01
    @owasp A08 AC-SEC-PLT-46
    In plain words: (JSON only, schema from a fixed registry, ).
    @dependencies none
    Class RTM: US-SEC01-012 | ST-SEC01-012-BE-01 | no contract | A08 AC-SEC-PLT-46
    """

    def run(self):
        """
        @method JobNamesService.run
        @story US-SEC01-012
        """
        # TODO: Queue jobs are JSON with a schema; no pickle, no object types
        raise NotImplementedError

