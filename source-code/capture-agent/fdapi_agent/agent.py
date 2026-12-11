"""
One check from start to end: challenge, burst, identify, result. The challenge lives 45 seconds on the server, so it is asked for
just before the photos are taken and used once. A result the agent cannot read is shown as "not recognised", never as a pass.
"""
from __future__ import annotations

import re
import time
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from fdapi_agent.api_client import ApiClient, ApiError
from fdapi_agent.flash_screen import COLOURS, FlashScreen, FlashScreenError
from fdapi_agent.frame_source import FrameSource, FrameSourceError

PHOTOS = 1  # ABC's terminal sends one photo for each check; --photos or FDAPI_PHOTOS_PER_CHECK raises it (1 to 5)
GAP_SECONDS = 0.3
TURN_PHOTOS = 5  # a turn takes longer than a still burst: 5 photos 0.4 second apart cover about 1.6 seconds
TURN_GAP_SECONDS = 0.4
TURN_SETTLE_SECONDS = 1.0  # the person reads the instruction and starts to turn before the first photo
FLASH_SETTLE_SECONDS = 0.35  # the camera needs a moment to adjust to the new colour before the photo
TURN_REQUIRED = "HEAD_TURN_CHALLENGE_REQUIRED"
TOKEN_FORM = re.compile(r"[A-Za-z0-9_-]{16,128}\Z", re.ASCII)
DIRECTIONS = {"turn_left": "left", "turn_right": "right"}


@dataclass(frozen=True)
class CheckResult:
    status: str  # recognised | not_recognised | error
    message: str
    employee_id: str | None = None
    score: float | None = None
    request_id: str | None = None
    seconds: float = 0.0


class CaptureAgent:
    def __init__(self, client: ApiClient, source: FrameSource, group_id: str, photos: int = PHOTOS, gap_seconds: float = GAP_SECONDS,
                 say: Callable[[str], None] | None = None, settle_seconds: float = TURN_SETTLE_SECONDS, flash: FlashScreen | None = None,
                 flash_settle_seconds: float = FLASH_SETTLE_SECONDS) -> None:
        self._flash, self._flash_settle = flash, flash_settle_seconds
        self._client, self._source, self._group, self._photos, self._gap = client, source, group_id, photos, gap_seconds
        self._tell, self._settle = say or (lambda _text: None), settle_seconds

    def check_once(self) -> CheckResult:
        started = time.monotonic()
        try:
            challenge, pictures = self._challenge_and_photos()
            try:
                answer = self._client.identify(pictures, challenge, self._group)
            except ApiError as asked:
                if asked.code != TURN_REQUIRED:
                    raise
                answer = self._turn_head(asked)
        except (FrameSourceError, FlashScreenError) as error:
            return CheckResult("error", str(error), seconds=time.monotonic() - started)
        except ApiError as error:
            if error.code == "HEAD_TURN_CHALLENGE_FAILED":  # a refusal of the person's check, not a fault: shown as not recognised, never retried here
                return CheckResult("not_recognised", "Not recognised. The head turn could not be confirmed.", seconds=time.monotonic() - started)
            return CheckResult("error", _say(error), request_id=None, seconds=time.monotonic() - started)
        return _read(answer, time.monotonic() - started)

    def _challenge_and_photos(self) -> tuple[str, list[bytes]]:
        """Without a flash screen: one challenge and a plain burst. With one: a challenge that asks for colours, then one photo while each colour fills the screen."""
        if self._flash is None:
            return self._client.challenge(), self._source.burst(self._photos, self._gap)
        challenge, colours = self._client.challenge_with_flash()
        if any(c not in COLOURS for c in colours):
            raise ApiError("failed", "The server sent a flash colour this program does not know.")
        pictures: list[bytes] = []
        try:
            for colour in colours:
                self._flash.show(colour)
                if self._flash_settle > 0:
                    time.sleep(self._flash_settle)
                pictures.extend(self._source.burst(1, 0))
        finally:
            self._flash.close()
        return challenge, pictures

    def _turn_head(self, asked: ApiError) -> dict[str, Any]:
        """
        The server found the burst borderline and asks for one head turn. Show its fixed instruction, wait a moment, take a longer burst while
        the head turns and send it once with the one-time token. Never asks twice: a second challenge, or a bad token, ends the check.
        """
        token, direction = asked.details.get("challenge_token"), asked.details.get("direction")
        if not isinstance(token, str) or not TOKEN_FORM.match(token) or direction not in DIRECTIONS:
            raise ApiError("failed", "The server asked for a head turn in a form this program cannot read.")
        side = DIRECTIONS[direction]
        self._tell(f"Please turn your head slowly to the {side} and keep looking towards the camera.")
        if self._settle > 0:
            time.sleep(self._settle)
        pictures = self._source.burst(max(self._photos, TURN_PHOTOS), TURN_GAP_SECONDS if self._gap > 0 else 0)
        return self._client.complete_head_turn(token, pictures)


def _say(error: ApiError) -> str:
    if error.code == "HEAD_TURN_CHALLENGE_FAILED":
        return "The head turn could not be confirmed. Please try again."
    if error.code == "INVALID_OR_REPLAYED_CHALLENGE":
        return "The time for the head turn ran out. Please try again."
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
