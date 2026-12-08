"""
@file     libs/database/services/test_per_call_repository_service.py
@module   Input handling
@description
  Tests of the per-call repository.
  In plain words: each call gets its own session; commit on success, rollback on failure.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-SEC01-010
@subtask  ST-SEC01-010-BE-04
"""
import asyncio

import pytest

from libs.database.services.per_call_repository_service import PerCallRepositoryService


class _Session:
    count = 0

    def __init__(self, log):
        self.log = log
        _Session.count += 1
        self.number = _Session.count

    async def __aenter__(self):
        self.log.append("open")
        return self

    async def __aexit__(self, *exc):
        self.log.append("close")

    async def commit(self):
        self.log.append("commit")

    async def rollback(self):
        self.log.append("rollback")


class _Repo:
    def __init__(self, session):
        self.session = session

    async def get(self, value):
        return (self.session.number, value)

    async def fail(self):
        raise RuntimeError("the call failed")

    def plain(self):
        return 1


class TestPerCallRepositoryService:
    """
    @class TestPerCallRepositoryService
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-04
    In plain words: the unit tests of the per-call repository.
    """

    def _make(self):
        log = []
        return PerCallRepositoryService(lambda: _Session(log), _Repo), log

    def test_a_call_opens_commits_and_closes(self):
        """@tc -"""
        repo, log = self._make()
        assert asyncio.run(repo.get(7))[1] == 7
        assert log == ["open", "commit", "close"]

    def test_each_call_gets_a_new_session(self):
        """@tc -"""
        repo, log = self._make()
        first, second = asyncio.run(repo.get(1)), asyncio.run(repo.get(2))
        assert log.count("open") == 2 and first[0] != second[0]

    def test_a_failure_rolls_back_and_is_raised_unchanged(self):
        """@tc -"""
        repo, log = self._make()
        with pytest.raises(RuntimeError, match="the call failed"):
            asyncio.run(repo.fail())
        assert log == ["open", "rollback", "close"]

    @pytest.mark.parametrize("name", ["plain", "missing", "_private", "__x__"])
    def test_only_public_async_methods_are_answered(self, name):
        """@tc -"""
        repo, _ = self._make()
        with pytest.raises(AttributeError):
            getattr(repo, name)
