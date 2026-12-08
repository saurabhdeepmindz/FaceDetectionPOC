"""
@file     libs/liveness/ports/challenge_store_port.py
@module   Device API: live person
@description
  Where challenges are kept for their short life.
  In plain words: `put` stores a challenge for its tenant with an expiry; `take` reads and deletes it in one step.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/ports/challenge_store_port.py
@lld-synced v0.1
@status   built
@story    US-API03-006
@subtask  ST-API03-006-BE-05
@contract C-API03-02
"""

from typing import Protocol


class ChallengeStorePort(Protocol):
    """
    @class ChallengeStorePort
    @story US-API03-006
    @subtask ST-API03-006-BE-05
    @contract C-API03-02
    In plain words: `put(challenge_id, tenant_id, ttl_seconds)`; `take(challenge_id)` returns the tenant id and removes the challenge, or None when it is unknown or expired. Two takes at once: one gets the value.
    @dependencies none
    Class RTM: US-API03-006 | ST-API03-006-BE-05 | C-API03-02
    """

    def put(self, challenge_id: str, tenant_id: str, ttl_seconds: int) -> None: ...

    def take(self, challenge_id: str) -> str | None: ...
