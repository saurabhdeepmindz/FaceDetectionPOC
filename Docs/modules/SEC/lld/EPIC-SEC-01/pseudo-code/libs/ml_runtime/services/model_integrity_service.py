"""
@file     libs/ml_runtime/services/model_integrity_service.py
@module   Configuration and delivery
@description
  at start-up; a changed file is refused.
  In plain words: at start-up; a changed file is refused. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/ml_runtime/services/model_integrity_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-024
@subtask  ST-SEC01-024-BE-04
"""

class ModelIntegrityService:
    """
    @class ModelIntegrityService
    @story US-SEC01-024
    @subtask ST-SEC01-024-BE-04
    @owasp A08 AC-SEC-PLT-44
    In plain words: at start-up; a changed file is refused.
    @dependencies models.manifest.json
    Class RTM: US-SEC01-024 | ST-SEC01-024-BE-04 | no contract | A08 AC-SEC-PLT-44
    """

    def verify_file(self, path):
        """
        @method ModelIntegrityService.verify_file
        @story US-SEC01-024
        """
        # TODO: step 1: Compare the SHA-256 with `models.manifest.json`; a changed file is refused (after fetch and at start-up) (uses `models.manifest.json`)
        raise NotImplementedError

    def verify_all(self):
        """
        @method ModelIntegrityService.verify_all
        @story US-SEC01-024
        """
        # TODO: Model checksum checked at fetch and start-up; a changed file is refused
        raise NotImplementedError

