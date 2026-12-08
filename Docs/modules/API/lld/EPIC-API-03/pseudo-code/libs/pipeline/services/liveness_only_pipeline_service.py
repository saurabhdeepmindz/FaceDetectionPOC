"""
@file     libs/pipeline/services/liveness_only_pipeline_service.py
@module   Access control
@description
  Integrator developer asks only whether a real person is in front of the camera.
  In plain words: Integrator developer asks only whether a real person is in front of the camera. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/pipeline/services/liveness_only_pipeline_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API03-001
@subtask  ST-API03-001-BE-06
@contract C-API03-01
"""

class LivenessOnlyPipelineService:
    """
    @class LivenessOnlyPipelineService
    @story US-API03-001
    @subtask ST-API03-001-BE-06
    @contract C-API03-01
    @owasp A01 AC-SEC-API-03-16
    In plain words: Integrator developer asks only whether a real person is in front of the camera.
    @dependencies none
    Class RTM: US-API03-001 | ST-API03-001-BE-06 | C-API03-01 | A01 AC-SEC-API-03-16
    """

    def run(self):
        """
        @method LivenessOnlyPipelineService.run
        @story US-API03-001
        """
        # TODO: step 1: Read the tenant switch for the standalone call; when it is off refuse with FORBIDDEN and run nothing (blue; stand-in: on). (uses PolicyReaderPort.read)
        # TODO: step 2: Consume the challenge if one was sent. (uses LivePersonPort.consume_challenge)
        # TODO: step 3: Decode the photos and run the presence gate with the check profile. Open point 5 of the epic asks whether the gate applies; HLD 12.4 says it does. (uses CaptureStageService.run)
        # TODO: step 4: Run the live-person service for the tier chosen by the input (burst, single photo, infrared added). The call ends here: no embedding, no search, no storage. (uses LivenessCheckService.check)
        # TODO: step 5: Record the call once, including a refusal. (uses CallRecordService.record)
        # TODO: step 6: Build the reply: verdict, tier, score band, reason code. Full signals only for administrator-scope keys and the log. (uses LivenessResponsePresenter.present)
        raise NotImplementedError

