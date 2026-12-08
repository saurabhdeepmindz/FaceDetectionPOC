"""
@file     libs/pipeline/services/gate_step_service.py
@module   Input handling
@description
  Gate refusal reply, hand-on to the live-person step, fail closed and audit row.
  In plain words: Gate refusal reply, hand-on to the live-person step, fail closed and audit row. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/pipeline/services/gate_step_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API04-002
@subtask  ST-API04-002-BE-05
@contract C-API04-02
"""

class GateStepService:
    """
    @class GateStepService
    @story US-API04-002
    @subtask ST-API04-002-BE-05
    @contract C-API04-02
    @owasp A04 AC-SEC-API-04-08
    @owasp A09 AC-SEC-API-04-09
    In plain words: Gate refusal reply, hand-on to the live-person step, fail closed and audit row.
    @dependencies CheckLogService.write, FrameAnalysisService.analyse, GateLimitsAdapterService.read, LogMaskingService.filter, PresenceGateService.evaluate
    Class RTM: US-API04-002 | ST-API04-002-BE-05 | C-API04-02 | A04 AC-SEC-API-04-08; A09 AC-SEC-API-04-09
    """

    def run(self):
        """
        @method GateStepService.run
        @story US-API04-002
        """
        # TODO: step 1: Read the limits with `GateLimitsAdapterService.read` (tenant from the key context). (uses `GateLimitsAdapterService.read`, `FrameAnalysisService.analyse`, `PresenceGateService.evaluate`, `GateStepService.record_refusal`)
        # TODO: step 2: Analyse the frame with `FrameAnalysisService.analyse`. (uses `GateLimitsAdapterService.read`, `FrameAnalysisService.analyse`, `PresenceGateService.evaluate`, `GateStepService.record_refusal`)
        # TODO: step 3: Evaluate with `PresenceGateService.evaluate`. (uses `GateLimitsAdapterService.read`, `FrameAnalysisService.analyse`, `PresenceGateService.evaluate`, `GateStepService.record_refusal`)
        # TODO: step 4: On a gate exception call `record_refusal`, then re-raise it for the standard handler (422). (uses `GateLimitsAdapterService.read`, `FrameAnalysisService.analyse`, `PresenceGateService.evaluate`, `GateStepService.record_refusal`)
        # TODO: step 5: Control (fail closed, AC-SEC-API-04-08): a `GateModelUnavailableException` is re-raised as 503 and never turned into a pass. (uses `GateLimitsAdapterService.read`, `FrameAnalysisService.analyse`, `PresenceGateService.evaluate`, `GateStepService.record_refusal`)
        # TODO: step 6: On a pass return the `GateResult` to the pipeline, which goes on to the live-person step. (uses `GateLimitsAdapterService.read`, `FrameAnalysisService.analyse`, `PresenceGateService.evaluate`, `GateStepService.record_refusal`)
        raise NotImplementedError

    def record_refusal(self):
        """
        @method GateStepService.record_refusal
        @story US-API04-002
        """
        # TODO: step 1: Build the row values: request id, tenant, endpoint, reason code, gate figures, time. No image, no template. (uses `CheckLogService.write` (EPIC-TEN-07), `LogMaskingService.filter`)
        # TODO: step 2: Control (audit, AC-SEC-API-04-09): call `CheckLogService.write` inside the check's transaction. (uses `CheckLogService.write` (EPIC-TEN-07), `LogMaskingService.filter`)
        raise NotImplementedError

