"""
@file     libs/liveness/policies/burst_decision_policy.py
@module   Input handling
@description
  Integrator developer gets one clear reason code for every spoof.
  In plain words: Integrator developer gets one clear reason code for every spoof. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/policies/burst_decision_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API03-003
@subtask  ST-API03-003-BE-04
@contract C-API03-01
"""

class BurstDecisionPolicy:
    """
    @class BurstDecisionPolicy
    @story US-API03-003
    @subtask ST-API03-003-BE-04
    @contract C-API03-01
    @owasp A02 AC-SEC-API-03-17
    In plain words: Integrator developer gets one clear reason code for every spoof.
    @dependencies none
    Class RTM: US-API03-003 | ST-API03-003-BE-04 | C-API03-01 | A02 AC-SEC-API-03-17
    """

    def decide(self):
        """
        @method BurstDecisionPolicy.decide
        @story US-API03-003
        """
        # TODO: step 1: Rule 1, frozen or duplicated frames: largest pixel change inside the face below 0.45. (uses BurstDecisionPolicy._rule_frozen (STATIC_REPLAY_DETECTED))
        # TODO: step 2: Rule 2, appearance: mean real score below 0.58, or any photo below 0.42, or fewer than half the photos real. (uses BurstDecisionPolicy._rule_appearance (SPOOF_DETECTED_MULTI_FRAME_PAD))
        # TODO: step 3: Rule 3, flat rigid motion: rigidity at or above 0.88, face flow speed at or above 1.2 and mean score below 0.85. (uses BurstDecisionPolicy._rule_planar (PLANAR_MOTION_SPOOF_DETECTED))
        # TODO: step 4: Rule 4, borderline: score 0.58 to 0.78, landmark movement below 0.0022 and glare above 0.08. (uses BurstDecisionPolicy._rule_borderline (BORDERLINE_LOW_MOTION_SPOOF))
        # TODO: step 5: Rule 5, screen glare: mean score below 0.72 and glare above 0.14. (uses BurstDecisionPolicy._rule_glare (SCREEN_GLARE_SPOOF_SUSPECTED))
        # TODO: step 6: None fired: live, with the pass code. Every value above is a setting read from `LivenessSettings` (POC default, calibrated on ABC pictures); a caller can never change one. (uses LivePassCode)
        raise NotImplementedError

    def _rule_frozen(self):
        """
        @method BurstDecisionPolicy._rule_frozen
        @story US-API03-003
        """
        # TODO: The refusal message and hint carry no threshold, model name or internal limit; detailed signals go to the log and to administrator-scope keys
        raise NotImplementedError

    def _rule_appearance(self):
        """
        @method BurstDecisionPolicy._rule_appearance
        @story US-API03-003
        """
        # TODO: The refusal message and hint carry no threshold, model name or internal limit; detailed signals go to the log and to administrator-scope keys
        raise NotImplementedError

    def _rule_planar(self):
        """
        @method BurstDecisionPolicy._rule_planar
        @story US-API03-003
        """
        # TODO: The refusal message and hint carry no threshold, model name or internal limit; detailed signals go to the log and to administrator-scope keys
        raise NotImplementedError

    def _rule_borderline(self):
        """
        @method BurstDecisionPolicy._rule_borderline
        @story US-API03-003
        """
        # TODO: The refusal message and hint carry no threshold, model name or internal limit; detailed signals go to the log and to administrator-scope keys
        raise NotImplementedError

    def _rule_glare(self):
        """
        @method BurstDecisionPolicy._rule_glare
        @story US-API03-003
        """
        # TODO: The refusal message and hint carry no threshold, model name or internal limit; detailed signals go to the log and to administrator-scope keys
        raise NotImplementedError

