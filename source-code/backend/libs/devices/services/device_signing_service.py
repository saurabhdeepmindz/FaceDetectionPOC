"""
@file     libs/devices/services/device_signing_service.py
@module   Device registry
@description
  Signed requests: a paired device proves who it is by signing each call instead of sending its key.
  In plain words: at pairing a device also gets a signing secret that the server can work out again from its own key (nothing new is stored). Each call carries the device key id, the time and a signature over the time, the method, the path and a hash of the body. A wrong, changed, old or repeated call is refused with the same answer.
@author   Project team
@version  0.1.0
@lld      EPIC-API-10
@pseudo-source none (R121)
@lld-synced v0.1
@status   built
@story    US-API10-009
@subtask  ST-API10-009-BE-01
@contract C-API10-09
@owasp   A01 A02 A04 A07
"""
import hashlib
import hmac
from typing import Any

from libs.common import KIND_KEY, ClockService, Principal, UnauthorizedException
from libs.devices.services.device_key_lookup_service import DEVICE_PREFIX, DEVICE_SCOPES

PURPOSE = b"fdapi-device-signing-secret-v1"
WINDOW_SECONDS = 300
MAX_KEPT = 20000
SIGNATURE_LENGTH = 64


class DeviceSigningService:
    """
    @class DeviceSigningService
    @story US-API10-009
    @subtask ST-API10-009-BE-01
    @contract C-API10-09
    @owasp A02 A04 A07
    In plain words: `secret_for(key_id)` is the signing secret of one device (only for the pairing answer and the checks); `sign(...)` is what a device computes; `authenticate(...)` gives the device's principal or refuses.
    @dependencies device key lookup, ClockService
    Class RTM: US-API10-009 | ST-API10-009-BE-01 | C-API10-09 | A02 A04 A07
    """

    def __init__(self, secret: bytes, lookup: Any, clock: ClockService | None = None, window_seconds: int = WINDOW_SECONDS) -> None:
        if len(secret) < 16:
            raise ValueError("the signing secret is too short")
        self._master = hmac.new(secret, PURPOSE, hashlib.sha256).digest()  # a key for this purpose only: the audit key itself never signs a call
        self._lookup, self._clock, self._window = lookup, clock or ClockService(), window_seconds
        self._seen: dict[str, float] = {}

    def secret_for(self, key_id: str) -> str:
        return hmac.new(self._master, key_id.encode("utf-8"), hashlib.sha256).hexdigest()

    @staticmethod
    def sign(secret: str, timestamp: int, method: str, path: str, body: bytes) -> str:
        """What the device computes: HMAC-SHA256 of 'timestamp, METHOD, path, SHA-256 of the body', one per line."""
        text = f"{int(timestamp)}\n{method.upper()}\n{path}\n{hashlib.sha256(body).hexdigest()}"
        return hmac.new(secret.encode("utf-8"), text.encode("utf-8"), hashlib.sha256).hexdigest()

    async def authenticate(self, key_id: object, timestamp: object, signature: object, method: str, path: str, body: bytes) -> Principal:
        """The device's principal, or UnauthorizedException (one body for every reason)."""
        refuse = UnauthorizedException("signature refused")
        if not isinstance(key_id, str) or not key_id.startswith(DEVICE_PREFIX) or len(key_id) > 64:
            raise refuse
        if not isinstance(signature, str) or len(signature) != SIGNATURE_LENGTH or not isinstance(timestamp, str) or not timestamp.isdigit() or len(timestamp) > 12:
            raise refuse
        now = self._clock.now_utc().timestamp()
        if abs(now - int(timestamp)) > self._window:
            raise refuse
        wanted = self.sign(self.secret_for(key_id), int(timestamp), method, path, body)
        if not hmac.compare_digest(signature.lower(), wanted):
            raise refuse
        row = await self._lookup.find_by_key_id(key_id)
        if row is None or row.get("status") != "active" or not row.get("tenant_id"):
            raise refuse
        if self._repeated(wanted, now):
            raise refuse
        return Principal(kind=KIND_KEY, subject_id=key_id, tenant_id=row["tenant_id"], scopes=frozenset(DEVICE_SCOPES))

    def _repeated(self, signature: str, now: float) -> bool:
        """True when the same signature was already used inside the window (a copied call); a used signature is kept only as long as it could still be valid."""
        if len(self._seen) >= MAX_KEPT:
            self._seen = {s: t for s, t in self._seen.items() if now - t <= self._window}
            if len(self._seen) >= MAX_KEPT:
                self._seen.clear()
        if signature in self._seen and now - self._seen[signature] <= 2 * self._window:
            return True
        self._seen[signature] = now
        return False
