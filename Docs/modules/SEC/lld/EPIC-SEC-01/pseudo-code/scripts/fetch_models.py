"""
@file     scripts/fetch_models.py
@module   Configuration and delivery
@description
  fixed arguments, no shell, approved address from settings, hash check after fetch.
  In plain words: fixed arguments, no shell, approved address from settings, hash check after fetch. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/fetch_models.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-024
@subtask  ST-SEC01-024-BE-05
"""

class ModelFetchScript:
    """
    @class ModelFetchScript
    @story US-SEC01-024
    @subtask ST-SEC01-024-BE-05
    @owasp A08 AC-SEC-PLT-34
    In plain words: fixed arguments, no shell, approved address from settings, hash check after fetch.
    @dependencies ModelIntegrityService
    Class RTM: US-SEC01-024 | ST-SEC01-024-BE-05 | no contract | A08 AC-SEC-PLT-34
    """

    def run(self):
        """
        @method ModelFetchScript.run
        @story US-SEC01-024
        """
        # TODO: step 1: Fixed arguments, no shell, address from settings, then `verify_file` for each file (uses `ModelIntegrityService`)
        raise NotImplementedError

