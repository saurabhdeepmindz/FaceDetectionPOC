"""
@file     tests/security/helpers/memory_session_repository.py
@module   Session and credentials
@description
  A session store kept in memory, with the same rules as the database one: lookup by hash, rotate keeps the old refresh hash, revoke keeps the first time.
  In plain words: lets the session security tests run without a database.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-SEC01-015
@subtask  ST-SEC01-015-BE-06
"""
import uuid

from libs.accounts.repositories.session.contract import SessionRepository


class MemorySessionRepository(SessionRepository):
    """
    @class MemorySessionRepository
    @story US-SEC01-015
    @subtask ST-SEC01-015-BE-06
    In plain words: the in-memory stand-in of the session store (tests only).
    @dependencies SessionRepository
    Class RTM: US-SEC01-015 | ST-SEC01-015-BE-06 | no contract
    """

    def __init__(self) -> None:
        self.rows: dict = {}

    async def get_by_access_hash(self, access_hash):
        return next((r for r in self.rows.values() if r.access_hash == access_hash), None)

    async def get_by_refresh_hash(self, refresh_hash):
        return next((r for r in self.rows.values() if refresh_hash in (r.refresh_hash, r.previous_refresh_hash)), None)

    async def insert(self, session):
        session.id = session.id or uuid.uuid4()
        self.rows[session.id] = session
        return session

    async def rotate(self, session_id, access_hash, refresh_hash, access_expires_at):
        row = self.rows.get(session_id)
        if row is None or row.revoked_at is not None:
            return False
        row.previous_refresh_hash, row.refresh_hash = row.refresh_hash, refresh_hash
        row.access_hash, row.access_expires_at = access_hash, access_expires_at
        return True

    async def revoke(self, session_id, now):
        row = self.rows[session_id]
        row.revoked_at = row.revoked_at or now

    async def touch(self, session_id, now, idle_expires_at):
        row = self.rows[session_id]
        if row.revoked_at is None:
            row.last_seen_at, row.idle_expires_at = now, idle_expires_at
