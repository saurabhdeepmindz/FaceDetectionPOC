"""
@file     libs/liveness/services/challenge_service.py
@module   Device API: live person
@description
  Issues and consumes the single-use challenge.
  In plain words: a random id kept 45 seconds for the tenant that asked; the first use removes it; another tenant's, used or expired ones are refused alike.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/services/challenge_service.py
@lld-synced v0.1
@status   built
@story    US-API03-006
@subtask  ST-API03-006-BE-04
@contract C-API03-02
"""

from dataclasses import dataclass
from datetime import datetime, timedelta

from config.liveness import LivenessSettings
from libs.common import ClockService, SecureTokenService
from libs.liveness.errors.invalid_challenge_exception import InvalidChallengeException
from libs.liveness.ports.challenge_store_port import ChallengeStorePort

COLOURS = ("red", "green", "blue", "yellow", "white")
FLASH_LENGTH = 4


@dataclass(frozen=True)
class IssuedChallenge:
    """What the caller gets: the id, when it ends, and the optional flash colours (measured but not part of the decision)."""

    challenge_id: str
    expires_at: datetime
    flash_sequence: tuple[str, ...] | None = None


class ChallengeService:
    """
    @class ChallengeService
    @story US-API03-006
    @subtask ST-API03-006-BE-04
    @contract C-API03-02
    @owasp A01 AC-SEC-API-03-14
    In plain words: `issue(tenant_id)` gives a challenge; `consume(tenant_id, challenge_id)` accepts it once for the same tenant, otherwise InvalidChallengeException; `accepts` is the yes-or-no form.
    @dependencies ChallengeStorePort, SecureTokenService, ClockService, LivenessSettings
    Class RTM: US-API03-006 | ST-API03-006-BE-04 | C-API03-02 | A01 AC-SEC-API-03-14
    """

    def __init__(self, store: ChallengeStorePort, clock: ClockService | None = None, settings: LivenessSettings | None = None,
                 tokens: SecureTokenService | None = None) -> None:
        self._store, self._clock = store, clock or ClockService()
        self._settings, self._tokens = settings or LivenessSettings(), tokens or SecureTokenService()

    def issue(self, tenant_id: str, with_flash: bool = False) -> IssuedChallenge:
        """
        @method ChallengeService.issue
        @story US-API03-006
        The tenant comes from the key, never from the caller's body. The store removes the challenge by itself after its life.
        """
        life = self._settings.challenge_life_seconds
        challenge_id = self._tokens.new_token(24)
        self._store.put(challenge_id, tenant_id, life)
        return IssuedChallenge(challenge_id, self._clock.now_utc() + timedelta(seconds=life), self._flash_sequence() if with_flash else None)

    def consume(self, tenant_id: str, challenge_id: str) -> None:
        """
        @method ChallengeService.consume
        @story US-API03-006
        @owasp A01 AC-SEC-API-03-14
        Reads and removes in one step. A challenge of another tenant is removed too and refused, so a guess cannot be retried.
        """
        if self._store.take(challenge_id) != tenant_id:
            raise InvalidChallengeException()

    def accepts(self, tenant_id: str, challenge_id: str) -> bool:
        """
        @method ChallengeService.accepts
        @story US-API03-006
        The yes-or-no form used by the pipeline: True once, False for every refused case.
        """
        try:
            self.consume(tenant_id, challenge_id)
        except InvalidChallengeException:
            return False
        return True

    def _flash_sequence(self) -> tuple[str, ...]:
        """
        @method ChallengeService._flash_sequence
        @story US-API03-006
        Four colours chosen with the secure random source.
        """
        digits = self._tokens.new_digits(6)[:FLASH_LENGTH]
        return tuple(COLOURS[int(d) % len(COLOURS)] for d in digits)
