"""
Talks to the two APIs with the standard library only. Every failure becomes `ApiError` with a plain message and a kind the agent can act on.
The device key goes in the X-API-Key header and nowhere else. A device that holds a signing secret (R121) sends no key at all: it signs each call (X-Device-Key-Id, X-Timestamp, X-Signature).
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import json
import time
import urllib.error
import urllib.request
from collections.abc import Callable
from typing import Any

Transport = Callable[[str, str, dict[str, str], bytes | None, float], tuple[int, bytes]]


class ApiError(Exception):
    def __init__(self, kind: str, message: str, status: int = 0, code: str | None = None, details: dict[str, Any] | None = None) -> None:
        super().__init__(message)
        self.kind, self.status, self.code, self.details = kind, status, code, details or {}


def urllib_transport(method: str, url: str, headers: dict[str, str], body: bytes | None, timeout: float) -> tuple[int, bytes]:
    if not url.startswith(("https://", "http://localhost", "http://127.0.0.1")):  # never a file: or custom scheme, whatever the caller passes
        raise ApiError("address", "Use an https:// address (plain http is only allowed for localhost).")
    request = urllib.request.Request(url, data=body, headers=headers, method=method)  # noqa: S310
    try:
        with urllib.request.urlopen(request, timeout=timeout) as answer:  # noqa: S310  # nosec B310 - the scheme is checked on the line above
            return answer.status, answer.read()
    except urllib.error.HTTPError as error:
        return error.code, error.read()
    except (urllib.error.URLError, TimeoutError, OSError) as error:
        raise ApiError("unreachable", "The server could not be reached.") from error


def checked_base(url: str) -> str:
    """A plain http(s) address; plain http only for the same PC (a test setup)."""
    clean = url.strip().rstrip("/")
    if clean.startswith("https://"):
        return clean
    if clean.startswith(("http://localhost", "http://127.0.0.1")):
        return clean
    raise ApiError("address", "Use an https:// address (plain http is only allowed for localhost).")


def _signed_headers(key_id_and_secret: str, secret: str, method: str, path: str, body: bytes) -> dict[str, str]:
    """The three headers of a signed call. Only the key id (the part before the dot) is sent; the signature covers the time, method, path and a hash of the body."""
    stamp = int(time.time())
    text = f"{stamp}\n{method.upper()}\n{path}\n{hashlib.sha256(body).hexdigest()}"
    return {"X-Device-Key-Id": key_id_and_secret.split(".")[0], "X-Timestamp": str(stamp),
            "X-Signature": hmac.new(secret.encode("utf8"), text.encode("utf8"), hashlib.sha256).hexdigest()}


class ApiClient:
    def __init__(self, admin_url: str | None, recognition_url: str | None, device_key: str | None = None, transport: Transport = urllib_transport, timeout: float = 20.0, signing_secret: str | None = None) -> None:
        self._signing = signing_secret
        self._admin = checked_base(admin_url) if admin_url else None
        self._recognition = checked_base(recognition_url) if recognition_url else None
        self._key, self._transport, self._timeout = device_key, transport, timeout

    def _call(self, base: str | None, method: str, path: str, body: dict[str, Any] | None, key: bool) -> dict[str, Any]:
        if base is None:
            raise ApiError("address", "The address of the server is not set.")
        headers = {"Accept": "application/json"}
        data = None
        if body is not None:
            headers["Content-Type"] = "application/json"
            data = json.dumps(body).encode("utf8")
        if key:
            if not self._key:
                raise ApiError("not_paired", "This PC is not paired. Run: fdapi-agent pair")
            if self._signing:
                headers.update(_signed_headers(self._key, self._signing, method, path, data or b""))
            else:
                headers["X-API-Key"] = self._key
        status, raw = self._transport(method, base + path, headers, data, self._timeout)
        try:
            payload = json.loads(raw.decode("utf8")) if raw else {}
        except ValueError:
            payload = {}
        if status == 200:
            return payload if isinstance(payload, dict) else {}
        code = (payload.get("error") or {}).get("code") if isinstance(payload, dict) and isinstance(payload.get("error"), dict) else None
        message = (payload.get("error") or {}).get("message") if code else None
        kind = {400: "invalid", 401: "refused", 403: "refused", 404: "unknown", 429: "slow_down", 503: "unavailable"}.get(status, "failed")
        details = (payload.get("error") or {}).get("details") if code else None
        raise ApiError(kind, message or f"The server answered {status}.", status, code if isinstance(code, str) else None, details if isinstance(details, dict) else None)

    def pair(self, code: str) -> dict[str, Any]:
        """Exchanges the one-time pairing code for the device key (shown here once)."""
        answer = self._call(self._admin, "POST", "/admin/v1/devices/pair", {"code": code.strip()}, key=False)
        if not isinstance(answer.get("device_key"), str):
            raise ApiError("failed", "The server did not send a device key.")
        return answer

    def challenge(self) -> str:
        data = self._call(self._recognition, "POST", "/v1/sessions/challenge", None, key=True).get("data") or {}
        challenge_id = data.get("challenge_id")
        if not isinstance(challenge_id, str):
            raise ApiError("failed", "The server did not send a challenge.")
        return challenge_id

    def challenge_with_flash(self) -> tuple[str, list[str]]:
        """A challenge that asks for flash colours: its id and the colours to show, one per photo (the check refuses an answer in any other form)."""
        data = self._call(self._recognition, "POST", "/v1/sessions/challenge?flash=true", None, key=True).get("data") or {}
        challenge_id, sequence = data.get("challenge_id"), data.get("flash_sequence")
        if not isinstance(challenge_id, str) or not isinstance(sequence, list) or not 2 <= len(sequence) <= 5 or not all(isinstance(c, str) for c in sequence):
            raise ApiError("failed", "The server did not send the flash colours.")
        return challenge_id, list(sequence)

    def identify(self, pictures: list[bytes], challenge_id: str, group_id: str) -> dict[str, Any]:
        return self._call(self._recognition, "POST", "/v1/faces/identify", identify_body(pictures, challenge_id, group_id), key=True)

    def complete_head_turn(self, token: str, pictures: list[bytes]) -> dict[str, Any]:
        """Finishes a check the server answered with HEAD_TURN_CHALLENGE_REQUIRED: the one-time token and a new burst taken while the head turns."""
        return self._call(self._recognition, "POST", "/v1/faces/challenge-complete", complete_body(pictures, token), key=True)


def complete_body(pictures: list[bytes], token: str) -> dict[str, Any]:
    """The request body of the challenge-complete call (checked against the real schema in the server's tests)."""
    return {"challenge_token": token, "frames": [base64.b64encode(p).decode("ascii") for p in pictures]}


def identify_body(pictures: list[bytes], challenge_id: str, group_id: str) -> dict[str, Any]:
    """The request body of the identify call (checked against the real schema in the server's tests)."""
    encoded = [base64.b64encode(p).decode("ascii") for p in pictures]
    # one photo goes as `image` (the server takes 2 to 5 as `frames`); the server then judges the live-person check on a single photo (a weaker tier)
    return {"image": encoded[0], "challenge_id": challenge_id, "group_id": group_id} if len(encoded) == 1 else {"frames": encoded, "challenge_id": challenge_id, "group_id": group_id}
