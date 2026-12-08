"""
@file     libs/recognition/policies/search_mode_policy.py
@module   Device API: recognition
@description
  Chooses an exact scan for small groups and the index for large ones.
  In plain words: below about 5,000 faces an exact scan is both exact and fast.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/recognition/policies/search_mode_policy.py
@lld-synced v0.1
@status   built
@story    US-API02-004
@subtask  ST-API02-004-BE-06
"""

from config.recognition import RecognitionSettings

EXACT_BELOW = RecognitionSettings().exact_scan_limit


class SearchModePolicy:
    """
    @class SearchModePolicy
    @story US-API02-004
    @subtask ST-API02-004-BE-06
    In plain words: `choose(group_size)` returns "exact" below 5,000 faces, else "index".
    @dependencies none
    Class RTM: US-API02-004 | ST-API02-004-BE-06 | no contract
    """

    def choose(self, group_size: int) -> str:
        """
        @method SearchModePolicy.choose
        @story US-API02-004
        """
        return "exact" if group_size < EXACT_BELOW else "index"
