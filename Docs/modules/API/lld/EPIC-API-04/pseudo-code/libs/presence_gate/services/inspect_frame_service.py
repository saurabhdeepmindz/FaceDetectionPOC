"""
@file     libs/presence_gate/services/inspect_frame_service.py
@module   Configuration and delivery
@description
  Inspect-frame guidance call.
  In plain words: Inspect-frame guidance call. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/services/inspect_frame_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API04-005
@subtask  ST-API04-005-BE-06
@contract C-API04-05
"""

class InspectFrameService:
    """
    @class InspectFrameService
    @story US-API04-005
    @subtask ST-API04-005-BE-06
    @contract C-API04-05
    In plain words: Inspect-frame guidance call.
    @dependencies FrameAnalysisService.analyse, GateHintPolicy.hint_for, GateLimitsAdapterService.read, PresenceGateService.assess, PresenceLimitsPolicy.resolve
    Class RTM: US-API04-005 | ST-API04-005-BE-06 | C-API04-05
    """

    def inspect(self):
        """
        @method InspectFrameService.inspect
        @story US-API04-005
        """
        # TODO: step 1: Read the limits with `GateLimitsAdapterService.read`; resolve for `mode` with `PresenceLimitsPolicy.resolve` (enroll gives the 20 % minimum). (uses `GateLimitsAdapterService.read`, `PresenceLimitsPolicy.resolve`, `FrameAnalysisService.analyse`, `PresenceGateService.assess`, `GateHintPolicy.hint_for`)
        # TODO: step 2: Analyse the frame with `FrameAnalysisService.analyse`. (uses `GateLimitsAdapterService.read`, `PresenceLimitsPolicy.resolve`, `FrameAnalysisService.analyse`, `PresenceGateService.assess`, `GateHintPolicy.hint_for`)
        # TODO: step 3: Call `PresenceGateService.assess` (the non-raising call): a refusal code is not an error here; it is returned as a hint with the figures (HTTP 200). (uses `GateLimitsAdapterService.read`, `PresenceLimitsPolicy.resolve`, `FrameAnalysisService.analyse`, `PresenceGateService.assess`, `GateHintPolicy.hint_for`)
        # TODO: step 4: `_hint_for`: take the hint text from `GateHintPolicy.hint_for`. (uses `GateLimitsAdapterService.read`, `PresenceLimitsPolicy.resolve`, `FrameAnalysisService.analyse`, `PresenceGateService.assess`, `GateHintPolicy.hint_for`)
        # TODO: step 5: Write nothing to the check log or the usage counter (AC-API-04-13, AC-API-04-14). Keep nothing between calls (AC-API-04-15). (uses `GateLimitsAdapterService.read`, `PresenceLimitsPolicy.resolve`, `FrameAnalysisService.analyse`, `PresenceGateService.assess`, `GateHintPolicy.hint_for`)
        # TODO: step 6: A model failure raises `GateModelUnavailableException` (503). (uses `GateLimitsAdapterService.read`, `PresenceLimitsPolicy.resolve`, `FrameAnalysisService.analyse`, `PresenceGateService.assess`, `GateHintPolicy.hint_for`)
        raise NotImplementedError

    def _hint_for(self):
        """
        @method InspectFrameService._hint_for
        @story US-API04-005
        """
        # TODO: steps of InspectFrameService._hint_for as the LLD slice describes them
        raise NotImplementedError

