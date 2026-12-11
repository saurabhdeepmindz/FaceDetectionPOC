"""
@file     libs/telemetry/services/signed_link_service.py
@module   Reports
@description
  Makes and checks the signed, short-lived download links of finished reports.
  In plain words: a link holds the tenant, the report and an end time, signed with a key made from the audit key for this one purpose; a changed link, another report's link or an old link is refused with the same answer.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.2.md
@pseudo-source none (R120)
@lld-synced v0.2
@status   built
@story    US-API06-013
@subtask  ST-API06-013-BE-03
@owasp    A01 A02 A03 A04 A09
"""
import base64
import hashlib
import hmac
import json
import uuid
from datetime import timedelta

from libs.common import ClockService

PURPOSE = b"fdapi-report-download-link-v1"
LIFE_SECONDS = 600
MAX_TOKEN = 400


class SignedLinkService:
    """
    @class SignedLinkService
    @story US-API06-013
    @subtask ST-API06-013-BE-03
    @owasp A01 A02 AC-SEC-API-06-06
    In plain words: `issue(tenant, job)` returns a token that works for 10 minutes; `verify(token)` returns (tenant, job) or None for any bad, changed or old token.
    @dependencies ClockService
    Class RTM: US-API06-013 | ST-API06-013-BE-03 | C-API06-03 | A01 A02
    """

    def __init__(self, secret: bytes, clock: ClockService | None = None, life_seconds: int = LIFE_SECONDS) -> None:
        if len(secret) < 16:
            raise ValueError("the signing secret is too short")
        self._key = hmac.new(secret, PURPOSE, hashlib.sha256).digest()  # a key for this purpose only: the audit key itself never signs a link
        self._clock, self._life = clock or ClockService(), life_seconds

    def _sign(self, body: bytes) -> str:
        return hmac.new(self._key, body, hashlib.sha256).hexdigest()

    def issue(self, tenant_id: uuid.UUID, job_id: uuid.UUID) -> tuple[str, int]:
        """The token and how many seconds it works."""
        ends = int((self._clock.now_utc() + timedelta(seconds=self._life)).timestamp())
        body = json.dumps({"t": str(tenant_id), "j": str(job_id), "e": ends}, separators=(",", ":")).encode("ascii")
        return base64.urlsafe_b64encode(body).decode("ascii").rstrip("=") + "." + self._sign(body), self._life

    def verify(self, token: object) -> tuple[uuid.UUID, uuid.UUID] | None:
        if not isinstance(token, str) or not 40 <= len(token) <= MAX_TOKEN or token.count(".") != 1:
            return None
        part, signature = token.split(".")
        try:
            body = base64.urlsafe_b64decode(part + "=" * (-len(part) % 4))
            fields = json.loads(body)
            tenant, job, ends = uuid.UUID(fields["t"]), uuid.UUID(fields["j"]), int(fields["e"])
        except (ValueError, KeyError, TypeError):
            return None
        if not hmac.compare_digest(signature, self._sign(body)):
            return None
        if self._clock.now_utc().timestamp() >= ends:
            return None
        return tenant, job
