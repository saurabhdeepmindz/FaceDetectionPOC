"""
@file     libs/presence_gate/services/inspect_frame_service.py
@module   Device API: presence gate
@description
  Tells a person how to stand, from one frame.
  In plain words: one frame in, a ready flag, a code, a hint and the figures out; nothing is logged, counted or kept.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/services/inspect_frame_service.py
@lld-synced v0.1
@status   built
@story    US-API04-005
@subtask  ST-API04-005-BE-06
@contract C-API04-05
"""

from dataclasses import dataclass
from typing import Any

from libs.presence_gate.models.gate_result_model import GateFigures
from libs.presence_gate.policies.gate_hint_policy import GateHintPolicy
from libs.presence_gate.policies.presence_limits_policy import PresenceLimitsPolicy
from libs.presence_gate.services.frame_analysis_service import FrameAnalysisService
from libs.presence_gate.services.presence_gate_service import PresenceGateService


@dataclass(frozen=True)
class InspectResult:
    """What the guidance call returns: ready, the gate code (None when ready), the hint and the figures."""

    ready: bool
    code: str | None
    hint: str
    figures: GateFigures


class InspectFrameService:
    """
    @class InspectFrameService
    @story US-API04-005
    @subtask ST-API04-005-BE-06
    @contract C-API04-05
    In plain words: `inspect(tenant_id, image, mode)` reads the limits of the tenant, analyses the frame, assesses it without raising for a refusal and returns an `InspectResult`.
    A model failure is the standard 503. It writes no log row and keeps nothing between calls.
    @dependencies GateLimitsAdapterService (any object with `read`), PresenceLimitsPolicy, FrameAnalysisService, PresenceGateService, GateHintPolicy
    Class RTM: US-API04-005 | ST-API04-005-BE-06 | C-API04-05
    """

    def __init__(self, limits_reader: Any, analysis: FrameAnalysisService, gate: PresenceGateService | None = None,
                 policy: PresenceLimitsPolicy | None = None, hints: GateHintPolicy | None = None) -> None:
        self._reader, self._analysis = limits_reader, analysis
        self._gate, self._policy, self._hints = gate or PresenceGateService(), policy or PresenceLimitsPolicy(), hints or GateHintPolicy()

    async def prepare(self, tenant_id: str) -> None:
        """Lets a limits reader that keeps saved values load them for this tenant first."""
        prepare = getattr(self._reader, "prepare", None)
        if prepare is not None:
            await prepare(tenant_id)

    def inspect(self, tenant_id: str, image: bytes, mode: str) -> InspectResult:
        """
        @method InspectFrameService.inspect
        @story US-API04-005
        """
        limits = self._policy.resolve(self._reader.read(tenant_id, None), mode)
        result = self._gate.assess(self._analysis.analyse(image), limits)
        return InspectResult(result.passed, result.code, self._hint_for(result.code), result.figures)

    def _hint_for(self, code: str | None) -> str:
        """
        @method InspectFrameService._hint_for
        @story US-API04-005
        """
        return self._hints.hint_for(code)
