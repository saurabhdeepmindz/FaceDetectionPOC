"""
@file     libs/pipeline/services/enrollment_pipeline_service.py
@module   Input handling
@description
  Integrator developer gets a clear reason when a photo is not good enough.
  In plain words: Integrator developer gets a clear reason when a photo is not good enough. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/services/enrollment_pipeline_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API01-002
@subtask  ST-API01-002-BE-10
@contract C-API01-01
"""

class EnrollmentPipelineService:
    """
    @class EnrollmentPipelineService
    @story US-API01-002
    @subtask ST-API01-002-BE-10
    @contract C-API01-01
    In plain words: Integrator developer gets a clear reason when a photo is not good enough.
    @dependencies none
    Class RTM: US-API01-002 | ST-API01-002-BE-10 | C-API01-01
    """

    def enroll(self):
        """
        @method EnrollmentPipelineService.enroll
        @story US-API01-002
        """
        # TODO: step 1: Read the effective requirement. (uses EnrolRequirementPolicy.effective)
        # TODO: step 2: Run the capture stage; a refusal raises PhotoRejectedException or the live-person refusal and ends the call. (uses CaptureStageService.run)
        # TODO: step 3: Embed the best photo with the current model; record the model version. (uses FaceEmbedderPort.embed)
        # TODO: step 4: Store employee and template in one unit of work. (uses EnrollmentService.store)
        # TODO: step 5: Record the call (also on a refusal) and return. (uses CallRecordService.record)
        raise NotImplementedError

    def _embed_best(self):
        """
        @method EnrollmentPipelineService._embed_best
        @story US-API01-002
        """
        # TODO: steps of EnrollmentPipelineService._embed_best as the LLD slice describes them
        raise NotImplementedError

