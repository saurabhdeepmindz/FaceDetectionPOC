"""
@file     libs/presence_gate/policies/gate_rules_policy.py
@module   Access control
@description
  Gate rules: face size, one foreground face, centre zone and head angles.
  In plain words: Gate rules: face size, one foreground face, centre zone and head angles. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/policies/gate_rules_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API04-001
@subtask  ST-API04-001-BE-12
@contract C-API04-01
"""

class GateRulesPolicy:
    """
    @class GateRulesPolicy
    @story US-API04-001
    @subtask ST-API04-001-BE-12
    @contract C-API04-01
    In plain words: Gate rules: face size, one foreground face, centre zone and head angles.
    @dependencies FaceFiguresService.area_of, GateLimits
    Class RTM: US-API04-001 | ST-API04-001-BE-12 | C-API04-01
    """

    def check_height(self):
        """
        @method GateRulesPolicy.check_height
        @story US-API04-001
        """
        # TODO: step 1: Height % must be at least the limit (18, or 20 at enrolment) and the height in pixels at least 80; else `RoamingTooFarException`. (uses `GateLimits`)
        raise NotImplementedError

    def check_centre(self):
        """
        @method GateRulesPolicy.check_centre
        @story US-API04-001
        """
        # TODO: steps of GateRulesPolicy.check_centre as the LLD slice describes them
        raise NotImplementedError

    def check_pose(self):
        """
        @method GateRulesPolicy.check_pose
        @story US-API04-001
        """
        # TODO: step 1: Yaw above the limit gives `HeadTurnedAwayException`; pitch gives `HeadTiltedAwayException`; roll gives `HeadTiltedRollException`. Mapping as suggested in Appendix B 3.
        raise NotImplementedError

    def check_dominance(self):
        """
        @method GateRulesPolicy.check_dominance
        @story US-API04-001
        """
        # TODO: step 1: Compare the area of the largest face with the next; below the ratio (1.8) raise `MultipleForegroundFacesException`; at or above it return the number of faces ignored. (uses `FaceFiguresService.area_of`)
        raise NotImplementedError

