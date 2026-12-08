"""
@file     libs/pipeline/services/check_pipeline_service.py
@module   Session and credentials
@description
  Integrator developer gets presence and live-person checks before any comparison.
  In plain words: Integrator developer gets presence and live-person checks before any comparison. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/pipeline/services/check_pipeline_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API02-002
@subtask  ST-API02-002-BE-01
@contract C-API02-01, C-API02-02
"""

class CheckPipelineService:
    """
    @class CheckPipelineService
    @story US-API02-002
    @subtask ST-API02-002-BE-01
    @contract C-API02-01, C-API02-02
    @owasp A04 AC-SEC-API-02-19
    @owasp A09 AC-SEC-API-02-17
    In plain words: Integrator developer gets presence and live-person checks before any comparison.
    @dependencies none
    Class RTM: US-API02-002 | ST-API02-002-BE-01 | C-API02-01, C-API02-02 | A04 AC-SEC-API-02-19; A09 AC-SEC-API-02-17
    """

    def verify(self):
        """
        @method CheckPipelineService.verify
        @story US-API02-002
        """
        # TODO: step 1: If challenge_id was sent, consume it once. Unknown, expired, used or another tenant's challenge is INVALID_OR_REPLAYED_CHALLENGE; no decision is returned. (uses CheckPipelineService.consume_challenge)
        # TODO: step 2: Read the tenant policy: presence check on or off, live-person check on or off, threshold and platform minimum. (uses PolicyReaderPort.read)
        # TODO: step 3: Run the capture stage with the check profile; stop with the code on a refusal. (uses CaptureStageService.run)
        # TODO: step 4: Embed the best photo. (uses FaceEmbedderPort.embed)
        # TODO: step 5: Verify or identify; the decision step applies the threshold. (uses VerifyService.verify; IdentifyService.identify)
        # TODO: step 6: Record the call once (also a refusal) with one usage count, in one unit of work. (uses CallRecordService.record)
        # TODO: step 7: List the checks that were off so the reply and the log row say 'not run' for each. (uses CheckPipelineService.skipped_checks)
        raise NotImplementedError

    def identify(self):
        """
        @method CheckPipelineService.identify
        @story US-API02-002
        """
        # TODO: A captured request replayed with a used or expired challenge is refused INVALID_OR_REPLAYED_CHALLENGE; no decision is returned
        raise NotImplementedError

    def _capture(self):
        """
        @method CheckPipelineService._capture
        @story US-API02-002
        """
        # TODO: A captured request replayed with a used or expired challenge is refused INVALID_OR_REPLAYED_CHALLENGE; no decision is returned
        raise NotImplementedError

    def skipped_checks(self):
        """
        @method CheckPipelineService.skipped_checks
        @story US-API02-002
        """
        # TODO: A captured request replayed with a used or expired challenge is refused INVALID_OR_REPLAYED_CHALLENGE; no decision is returned
        raise NotImplementedError

class CheckPipelineService:
    """
    @class CheckPipelineService
    @story US-API02-013
    @subtask ST-API02-013-BE-01
    @contract C-API02-01, C-API02-02
    @owasp A04 AC-SEC-API-02-19
    @owasp A09 AC-SEC-API-02-17
    In plain words: Integrator developer cannot replay a captured request.
    @dependencies none
    Class RTM: US-API02-013 | ST-API02-013-BE-01 | C-API02-01, C-API02-02 | A04 AC-SEC-API-02-19; A09 AC-SEC-API-02-17
    """

    def consume_challenge(self):
        """
        @method CheckPipelineService.consume_challenge
        @story US-API02-013
        """
        # TODO: A captured request replayed with a used or expired challenge is refused INVALID_OR_REPLAYED_CHALLENGE; no decision is returned
        raise NotImplementedError

