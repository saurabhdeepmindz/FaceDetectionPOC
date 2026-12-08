"""
@file     libs/presence_gate/services/presence_gate_service.py
@module   Access control
@description
  Gate rules: face size, one foreground face, centre zone and head angles.
  In plain words: Gate rules: face size, one foreground face, centre zone and head angles. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/services/presence_gate_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API04-001
@subtask  ST-API04-001-BE-13
@contract C-API04-01
"""

class PresenceGateService:
    """
    @class PresenceGateService
    @story US-API04-001
    @subtask ST-API04-001-BE-13
    @contract C-API04-01
    In plain words: Gate rules: face size, one foreground face, centre zone and head angles.
    @dependencies FaceFiguresService.area_of, FaceFiguresService.measure, GateRulesPolicy.check_centre, GateRulesPolicy.check_dominance, GateRulesPolicy.check_height, GateRulesPolicy.check_pose
    Class RTM: US-API04-001 | ST-API04-001-BE-13 | C-API04-01
    """

    def assess(self):
        """
        @method PresenceGateService.assess
        @story US-API04-001
        """
        # TODO: step 1: Take `FrameFaces` and `GateLimits`. If no face has confidence at least 0.72, return a refused `GateResult` with `NO_FACE` and zero figures. (uses `FaceFiguresService.area_of`, `FaceFiguresService.measure`, `GateRulesPolicy.check_height`, `GateRulesPolicy.check_centre`, `GateRulesPolicy.check_pose`, `GateRulesPolicy.check_dominance`)
        # TODO: step 2: `_main_face`: order faces by area with `FaceFiguresService.area_of`; take the largest. (uses `FaceFiguresService.area_of`, `FaceFiguresService.measure`, `GateRulesPolicy.check_height`, `GateRulesPolicy.check_centre`, `GateRulesPolicy.check_pose`, `GateRulesPolicy.check_dominance`)
        # TODO: step 3: Measure the largest face with `FaceFiguresService.measure` (height %, centre offset %, yaw, pitch, roll). (uses `FaceFiguresService.area_of`, `FaceFiguresService.measure`, `GateRulesPolicy.check_height`, `GateRulesPolicy.check_centre`, `GateRulesPolicy.check_pose`, `GateRulesPolicy.check_dominance`)
        # TODO: step 4: Run `GateRulesPolicy.check_height`, `check_centre`, `check_pose` in this order; the first refusal ends the call with its code and the figures. (uses `FaceFiguresService.area_of`, `FaceFiguresService.measure`, `GateRulesPolicy.check_height`, `GateRulesPolicy.check_centre`, `GateRulesPolicy.check_pose`, `GateRulesPolicy.check_dominance`)
        # TODO: step 5: If more than one face: `GateRulesPolicy.check_dominance`; a pass returns the count of the others as `background_faces_ignored`. (uses `FaceFiguresService.area_of`, `FaceFiguresService.measure`, `GateRulesPolicy.check_height`, `GateRulesPolicy.check_centre`, `GateRulesPolicy.check_pose`, `GateRulesPolicy.check_dominance`)
        # TODO: step 6: Return a passed `GateResult` with the figures. (uses `FaceFiguresService.area_of`, `FaceFiguresService.measure`, `GateRulesPolicy.check_height`, `GateRulesPolicy.check_centre`, `GateRulesPolicy.check_pose`, `GateRulesPolicy.check_dominance`)
        raise NotImplementedError

    def evaluate(self):
        """
        @method PresenceGateService.evaluate
        @story US-API04-001
        """
        # TODO: step 1: Call `assess`. (uses `PresenceGateService.assess`)
        # TODO: step 2: If refused, raise the exception of the code (a small table from code to exception class); the exception carries the figures and the code. (uses `PresenceGateService.assess`)
        # TODO: step 3: If passed, return the `GateResult` to the pipeline. The gate never decides a match or a spoof. (uses `PresenceGateService.assess`)
        raise NotImplementedError

    def _main_face(self):
        """
        @method PresenceGateService._main_face
        @story US-API04-001
        """
        # TODO: steps of PresenceGateService._main_face as the LLD slice describes them
        raise NotImplementedError

