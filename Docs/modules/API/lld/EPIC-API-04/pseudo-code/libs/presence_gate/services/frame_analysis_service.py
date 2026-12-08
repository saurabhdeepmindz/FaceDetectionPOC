"""
@file     libs/presence_gate/services/frame_analysis_service.py
@module   Access control
@description
  Gate rules: face size, one foreground face, centre zone and head angles.
  In plain words: Gate rules: face size, one foreground face, centre zone and head angles. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/services/frame_analysis_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API04-001
@subtask  ST-API04-001-BE-14
@contract C-API04-01
"""

class FrameAnalysisService:
    """
    @class FrameAnalysisService
    @story US-API04-001
    @subtask ST-API04-001-BE-14
    @contract C-API04-01
    In plain words: Gate rules: face size, one foreground face, centre zone and head angles.
    @dependencies FaceDetectorPort.detect, HeadPosePort.estimate, ModelIntegrityCheck.verify
    Class RTM: US-API04-001 | ST-API04-001-BE-14 | C-API04-01
    """

    def analyse(self):
        """
        @method FrameAnalysisService.analyse
        @story US-API04-001
        """
        # TODO: step 1: Ask the image check (platform) to decode the frame; a bad image raises the platform `INVALID_IMAGE` error. (uses `FaceDetectorPort.detect`, `HeadPosePort.estimate`, `ModelIntegrityCheck.verify`)
        # TODO: step 2: Ask `FaceDetectorPort.detect` for faces and `HeadPosePort.estimate` for each face. Control (fail closed): a port failure or a checksum mismatch raises `GateModelUnavailableException` (slice B). (uses `FaceDetectorPort.detect`, `HeadPosePort.estimate`, `ModelIntegrityCheck.verify`)
        # TODO: step 3: Return `FrameFaces` with the frame size. (uses `FaceDetectorPort.detect`, `HeadPosePort.estimate`, `ModelIntegrityCheck.verify`)
        raise NotImplementedError

