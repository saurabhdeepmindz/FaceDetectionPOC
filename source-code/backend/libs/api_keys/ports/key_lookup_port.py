"""
@file     libs/api_keys/ports/key_lookup_port.py
@module   Session and credentials
@description
  The read the key verifier needs: one key record by its public `key_id`.
  In plain words: the verifier asks this port for a key record; EPIC-TEN-05 supplies the database version.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@status   built
@story    US-SEC01-013, US-SEC01-001
@subtask  ST-SEC01-013-BE-04
"""
from typing import Protocol


class KeyLookupPort(Protocol):
    """
    @class KeyLookupPort
    @story US-SEC01-013, US-SEC01-001
    @subtask ST-SEC01-013-BE-04
    In plain words: returns a dict with `key_hash` (SHA-256 hex), `tenant_id`, `status` and `scopes`, or None.
    @dependencies none
    Class RTM: US-SEC01-013, US-SEC01-001 | ST-SEC01-013-BE-04 | no contract
    """

    async def find_by_key_id(self, key_id: str) -> dict | None: ...
