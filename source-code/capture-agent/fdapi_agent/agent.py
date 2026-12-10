"""
One check from start to end: challenge, burst, identify, result. The challenge lives 45 seconds on the server, so it is asked for
just before the photos are taken and used once. A result the agent cannot read is shown as "not recognised", never as a pass.
"""
from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Any

from fdapi_agent.api_client import ApiClient, ApiError
from fdapi_agent.frame_source import FrameSource, FrameSourceError

PHOTOS = 3
GAP_SECONDS = 0.3


@dataclass(frozen=True)
class CheckResult:
    status: str  # recognised | not_recognised | error
    message: str
    employee_id: str | None = None
    score: float | None = None
    request_id: str | None = None
    seconds: float = 0.0


class CaptureAgent:
    def __init__(self, client: ApiClient, source: FrameSource, group_id: str, photos: int = PHOTOS, gap_seconds: float = GAP_SECONDS) -> None:
        self._client, self._source, self._group, self._photos, self._gap = client, source, group_id, photos, gap_seconds

    def check_once(self) -> CheckResult:
        started = time.monotonic()
        try:
            challenge = self._client.challenge()
            pictures = self._source.burst(self._photos, self._gap)
            answer = self._client.identify(pictures, challenge, self._group)
        except FrameSourceError as error:
            return CheckResult("error", str(error), seconds=time.monotonic() - started)
        except ApiError as error:
            return CheckResult("error", _say(error), request_id=None, seconds=time.monotonic() - started)
        return _read(answer, time.monotonic() - started)


def _say(error: ApiError) -> str:
    return {
        "refused": "This PC is not allowed to check. Ask the administrator to pair it again.",
        "slow_down": "Too many checks at once. Wait a moment.",
        "unavailable": "The service is not ready. Try again shortly.",
        "unreachable": "The server could not be reached. Check the network.",
        "not_paired": str(error),
        "invalid": str(error),
    }.get(error.kind, str(error))


def _read(answer: dict[str, Any], seconds: float) -> CheckResult:
    """Reads `data.matched`, `data.best_match.external_user_id`, `data.best_similarity` and `data.liveness`; anything else is "not recognised"."""
    data = answer.get("data") if isinstance(answer.get("data"), dict) else {}
    request_id = answer.get("request_id") if isinstance(answer.get("request_id"), str) else None
    live = data.get("liveness") if isinstance(data.get("liveness"), dict) else {}
    best = data.get("best_match") if isinstance(data.get("best_match"), dict) else None
    if data.get("matched") is True and best is not None and isinstance(best.get("external_user_id"), str):
        score = data.get("best_similarity") if isinstance(data.get("best_similarity"), (int, float)) else None
        return CheckResult("recognised", f"Recognised: {best['external_user_id']}", best["external_user_id"], score, request_id, seconds)
    if live.get("is_live") is False:
        return CheckResult("not_recognised", "Not recognised. The live-person check did not pass.", request_id=request_id, seconds=seconds)
    return CheckResult("not_recognised", "Not recognised.", request_id=request_id, seconds=seconds)
