"""
@file    __init__.py
@module  presence_gate
@author  Deepmindz
@version 0.1.0
@since   2026-12-05
@status  built
"""
# The public door of the library: export here what other code may use.
from libs.presence_gate.errors.face_off_center_exception import FaceOffCenterException
from libs.presence_gate.errors.gate_model_unavailable_exception import GateModelUnavailableException
from libs.presence_gate.errors.gate_refusal_exception import GateRefusalException
from libs.presence_gate.errors.head_tilted_away_exception import HeadTiltedAwayException
from libs.presence_gate.errors.head_tilted_roll_exception import HeadTiltedRollException
from libs.presence_gate.errors.head_turned_away_exception import HeadTurnedAwayException
from libs.presence_gate.errors.multiple_foreground_faces_exception import MultipleForegroundFacesException
from libs.presence_gate.errors.no_face_exception import NoFaceException
from libs.presence_gate.errors.roaming_too_far_exception import RoamingTooFarException
from libs.presence_gate.models.frame_faces_model import FaceBox, FrameFaces
from libs.presence_gate.models.gate_limits_model import GateLimits
from libs.presence_gate.models.gate_result_model import GateFigures, GateResult
from libs.presence_gate.policies.gate_hint_policy import GateHintPolicy
from libs.presence_gate.policies.gate_limit_range_policy import GateLimitRangePolicy
from libs.presence_gate.policies.gate_rules_policy import GateRulesPolicy
from libs.presence_gate.policies.presence_limits_policy import PresenceLimitsPolicy
from libs.presence_gate.ports.gate_limits_port import GateLimitsPort
from libs.presence_gate.services.default_gate_limits_service import DefaultGateLimitsService
from libs.presence_gate.services.face_figures_service import FaceFiguresService
from libs.presence_gate.services.frame_analysis_service import FrameAnalysisService
from libs.presence_gate.services.inspect_frame_service import InspectFrameService, InspectResult
from libs.presence_gate.services.presence_gate_service import PresenceGateService

__all__ = ['DefaultGateLimitsService', 'FaceBox', 'FaceFiguresService', 'FaceOffCenterException', 'FrameAnalysisService', 'FrameFaces', 'GateFigures', 'GateHintPolicy', 'GateLimitRangePolicy', 'GateLimits', 'GateLimitsPort', 'GateModelUnavailableException', 'GateRefusalException', 'GateResult', 'GateRulesPolicy', 'HeadTiltedAwayException', 'HeadTiltedRollException', 'HeadTurnedAwayException', 'InspectFrameService', 'InspectResult', 'MultipleForegroundFacesException', 'NoFaceException', 'PresenceGateService', 'PresenceLimitsPolicy', 'RoamingTooFarException']
