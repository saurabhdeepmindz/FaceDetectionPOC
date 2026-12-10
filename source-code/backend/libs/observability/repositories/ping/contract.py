"""
@file     libs/observability/repositories/ping/contract.py
@module   Operations
@description
  The contract of the database ping.
  In plain words: one question to the database, "are you there?"; it reads no data.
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
from abc import ABC, abstractmethod


class PingRepository(ABC):
    """
    @class PingRepository
    @story US-API06-002
    @subtask ST-API06-002-BE-02
    In plain words: `ping()` returns when the database answers and raises when it does not.
    @dependencies none
    Class RTM: US-API06-002 | ST-API06-002-BE-02 | C-API06-02 | A05
    """

    @abstractmethod
    async def ping(self) -> None: ...
