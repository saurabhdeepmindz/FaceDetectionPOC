"""
@file     libs/liveness/enums/live_pass_code_enum.py
@module   Device API: live person
@description
  The pass codes of a live-person check.
  In plain words: which way a person was confirmed live.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/enums/live_pass_code_enum.py
@lld-synced v0.1
@status   built
@story    US-API03-003
@subtask  ST-API03-003-BE-01
"""

from enum import StrEnum


class LivePassCode(StrEnum):
    """
    @class LivePassCode
    @story US-API03-003
    @subtask ST-API03-003-BE-01
    In plain words: the code returned when a check passes: burst, burst with a one-time challenge, or a single photo.
    @dependencies none
    Class RTM: US-API03-003 | ST-API03-003-BE-01 | no contract
    """

    LIVE_MULTI_FRAME_VERIFIED = "LIVE_MULTI_FRAME_VERIFIED"
    LIVE_CHALLENGE_FLOW_VERIFIED = "LIVE_CHALLENGE_FLOW_VERIFIED"
    LIVE_PASSIVE_VERIFIED = "LIVE_PASSIVE_VERIFIED"
    LIVE_3D_HEAD_TURN_VERIFIED = "LIVE_3D_HEAD_TURN_VERIFIED"
