"""
@file     libs/liveness/ports/turn_store_port.py
@module   Device API: live person
@description
  Port of the store of open head-turn challenges.
  In plain words: `put(token, record, ttl_seconds)`; `take(token)` returns the record and removes it, or None. The record is plain text with no face data.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.2.md
@pseudo-source none (R106)
@lld-synced v0.2
@status   built
@story    US-API03-018
@subtask  ST-API03-018-BE-01
@contract C-API03-03
"""
from typing import Protocol


class TurnStorePort(Protocol):
    """
    @class TurnStorePort
    @story US-API03-018
    @subtask ST-API03-018-BE-01
    @contract C-API03-03
    In plain words: `put(token, record, ttl_seconds)` keeps one open challenge for a short time; `take(token)` returns it and removes it in the same step,
    or None when it is unknown or ended. Two takes at once: one gets the record. The record is JSON text with no picture and no face template.
    @dependencies none
    Class RTM: US-API03-018 | ST-API03-018-BE-01 | C-API03-03
    """

    def put(self, token: str, record: str, ttl_seconds: int) -> None: ...
    def take(self, token: str) -> str | None: ...
