"""
@file     libs/observability/repositories/ping/database.py
@module   Operations
@description
  The PostgreSQL ping: the one statement `SELECT 1`, no table, no tenant data.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API06-002
@subtask  ST-API06-002-BE-02
@contract C-API06-02
@owasp    A05
"""
from typing import Any

from sqlalchemy import text

from libs.observability.repositories.ping.contract import PingRepository

PING = text("SELECT 1")


class PingDatabaseRepository(PingRepository):
    """
    @class PingDatabaseRepository
    @story US-API06-002
    @subtask ST-API06-002-BE-02
    In plain words: opens a session from the factory, runs `SELECT 1`, closes it.
    @dependencies async session factory
    Class RTM: US-API06-002 | ST-API06-002-BE-02 | C-API06-02 | A05
    """

    def __init__(self, factory: Any) -> None:
        self._factory = factory

    async def ping(self) -> None:
        async with self._factory() as session:
            await session.execute(PING)
