"""
@file     libs/database/services/per_call_repository_service.py
@module   Input handling
@description
  A repository that opens its own session for each call.
  In plain words: services live as long as the app but the database repositories take a session when they are made; this joins the two: each call gets a fresh session, a good call is committed, a failed call is rolled back and raised.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-SEC01-010
@subtask  ST-SEC01-010-BE-04
"""
import inspect
from collections.abc import Awaitable, Callable
from typing import Any


class PerCallRepositoryService:
    """
    @class PerCallRepositoryService
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-04
    @owasp A04 AC-SEC-PLT-24
    In plain words: `PerCallRepositoryService(factory, Repository)` answers every public async method of the repository class; each call opens a session, builds the repository on it,
    runs the method, commits and closes. A failure rolls back and is raised unchanged. It is for single calls; steps that must succeed or fail together use the unit of work.
    @dependencies a session factory, a repository class
    Class RTM: US-SEC01-010 | ST-SEC01-010-BE-04 | no contract | A04 AC-SEC-PLT-24
    """

    def __init__(self, factory: Callable[[], Any], repository: type) -> None:
        self._factory, self._repository = factory, repository

    def __getattr__(self, name: str) -> Callable[..., Awaitable[Any]]:
        if name.startswith("_"):
            raise AttributeError(name)
        method = getattr(self._repository, name, None)
        if method is None or not inspect.iscoroutinefunction(method):
            raise AttributeError(f"{self._repository.__name__} has no async method {name}")

        async def call(*args: Any, **kwargs: Any) -> Any:
            async with self._factory() as session:
                try:
                    result = await getattr(self._repository(session), name)(*args, **kwargs)
                    await session.commit()
                    return result
                except BaseException:
                    await session.rollback()
                    raise

        return call
