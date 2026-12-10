"""
@file     libs/liveness/services/head_turn_challenge_service.py
@module   Device API: live person
@description
  Issues and consumes the single-use head-turn challenge.
  In plain words: a random token kept 35 seconds for the tenant and the call that asked; it names a direction; the first use removes it; another tenant's, used or ended ones are refused alike.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.2.md
@pseudo-source none (R106)
@lld-synced v0.2
@status   built
@story    US-API03-018
@subtask  ST-API03-018-BE-02
@contract C-API03-03
@owasp   A01 AC-SEC-API-03-20
"""
import json
from dataclasses import dataclass

from config.liveness import LivenessSettings
from libs.common import SecureTokenService
from libs.liveness.ports.turn_store_port import TurnStorePort

DIRECTIONS = ("turn_left", "turn_right")  # the person's own left and right, on a camera picture that is not mirrored: turn_left moves the nose to the right of the picture
FORM = ("tenant_id", "call", "group_id", "external_user_id", "direction", "top_k", "threshold")


@dataclass(frozen=True)
class TurnRecord:
    """What an open challenge remembers: who asked, which check was refused and the direction. No picture, no template."""

    tenant_id: str
    call: str  # "verify" or "identify"
    group_id: str
    direction: str
    external_user_id: str | None = None
    top_k: int | None = None
    threshold: float | None = None


@dataclass(frozen=True)
class IssuedTurn:
    """What the caller gets back: the token, the direction, the least turn, the life and a fixed sentence to show."""

    token: str
    direction: str
    required_yaw_change: float
    expires_in_seconds: int
    instruction: str


class HeadTurnChallengeService:
    """
    @class HeadTurnChallengeService
    @story US-API03-018
    @subtask ST-API03-018-BE-02
    @contract C-API03-03
    @owasp A01 AC-SEC-API-03-20
    In plain words: `issue(record)` stores the challenge (the direction is chosen with the secure random source) and returns an `IssuedTurn`; `consume(tenant_id, token)`
    returns the `TurnRecord` once, for the same tenant, otherwise None. A token of another tenant is removed too, so a guess cannot be retried.
    A store that fails raises to the caller (the call is then refused with 503, never let through).
    @dependencies TurnStorePort, SecureTokenService, LivenessSettings
    Class RTM: US-API03-018 | ST-API03-018-BE-02 | C-API03-03 | A01 AC-SEC-API-03-20
    """

    def __init__(self, store: TurnStorePort, settings: LivenessSettings | None = None, tokens: SecureTokenService | None = None) -> None:
        self._store, self._s, self._tokens = store, settings or LivenessSettings(), tokens or SecureTokenService()

    def issue(self, tenant_id: str, call: str, group_id: str, external_user_id: str | None = None, top_k: int | None = None,
              threshold: float | None = None) -> IssuedTurn:
        """
        @method HeadTurnChallengeService.issue
        @story US-API03-018
        The tenant comes from the key, never from the caller's body.
        """
        direction = DIRECTIONS[int(self._tokens.new_digits(6)) % 2]
        record = TurnRecord(tenant_id, call, group_id, direction, external_user_id, top_k, threshold)
        token = self._tokens.new_token(24)
        life = self._s.head_turn_life_seconds
        self._store.put(token, json.dumps({name: getattr(record, name) for name in FORM}), life)
        side = "left" if direction == "turn_left" else "right"
        return IssuedTurn(token, direction, self._s.head_turn_min_yaw_change, life, f"Turn your head slightly to your {side} while the photos are taken.")

    def consume(self, tenant_id: str, token: str) -> TurnRecord | None:
        """
        @method HeadTurnChallengeService.consume
        @story US-API03-018
        @owasp A01 AC-SEC-API-03-20
        Reads and removes in one step; a record that is not valid text, has an unknown direction or belongs to another tenant gives None.
        """
        raw = self._store.take(token)
        if raw is None:
            return None
        try:
            data = json.loads(raw)
            record = TurnRecord(**{name: data[name] for name in FORM})
        except (ValueError, KeyError, TypeError):
            return None
        return record if record.tenant_id == tenant_id and record.direction in DIRECTIONS and record.call in ("verify", "identify") else None
