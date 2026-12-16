"""
@file     apps/recognition_api/runtime/capture_inspect_service.py
@module   Device API: presence gate
@description
  The guidance call's service: tells a person how to stand, using the very gate and limits that verify, identify and enrol use.
  In plain words: one frame in; the answer is "ready" only when a check with that picture would pass the photo gate (one clear, sharp, bright, centred, frontal face, no second face),
  so the guide and the check can never disagree; the figures of the face come back either way; nothing is logged, counted or kept.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@pseudo-source none (change after the Railway test of 16 December 2026)
@lld-synced v0.1
@status   built
@story    US-API04-005
@subtask  ST-API04-005-BE-07
@contract C-API04-05
"""
from typing import Any

from libs.ml_runtime import InvalidImageException, ModelIntegrityException
from libs.presence_gate import GateFigures, GateHintPolicy, GateModelUnavailableException, InspectResult

MODES = ("verify", "enroll")
MODEL_FAILURES = (OSError, RuntimeError, ValueError, ModelIntegrityException)


class CaptureInspectService:
    """
    @class CaptureInspectService
    @story US-API04-005
    @subtask ST-API04-005-BE-07
    @contract C-API04-05
    In plain words: `await prepare(tenant_id)` loads the tenant's saved limits; `inspect(tenant_id, image, mode)` returns an `InspectResult` from `CaptureStageService.inspect`,
    the same gate and profile a check uses. A mode other than verify or enroll is a ValueError; a failing model is the standard 503; a picture that cannot be read is INVALID_IMAGE (400).
    @dependencies CaptureStageService (any object with `inspect`), SavedPolicyReader (any object with `prepare`), GateHintPolicy
    Class RTM: US-API04-005 | ST-API04-005-BE-07 | C-API04-05 | no owasp
    """

    def __init__(self, capture: Any, policy: Any = None, hints: GateHintPolicy | None = None) -> None:
        self._capture, self._policy, self._hints = capture, policy, hints or GateHintPolicy()

    async def prepare(self, tenant_id: str) -> None:
        """Lets the policy reader load the saved values of this tenant first (at most one read in 30 seconds)."""
        prepare = getattr(self._policy, "prepare", None)
        if prepare is not None:
            await prepare(tenant_id)

    def inspect(self, tenant_id: str, image: bytes, mode: str) -> InspectResult:
        """
        @method CaptureInspectService.inspect
        @story US-API04-005
        """
        if mode not in MODES:
            raise ValueError("mode")
        try:
            verdict = self._capture.inspect(tenant_id, image)
        except InvalidImageException:
            raise
        except MODEL_FAILURES:
            raise GateModelUnavailableException() from None
        known = {name: value for name, value in dict(verdict.figures).items() if name in GateFigures.__dataclass_fields__}
        return InspectResult(bool(verdict.passed), None if verdict.passed else verdict.code, self._hints.hint_for(None if verdict.passed else verdict.code), GateFigures(**known))
