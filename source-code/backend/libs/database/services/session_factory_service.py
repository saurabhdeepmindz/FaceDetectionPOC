"""
@file     libs/database/services/session_factory_service.py
@module   Platform database
@description
  Builds the async session factory from a database URL.
  In plain words: one place creates the engine (connection check before use, no logging of the URL) so apps never import sqlalchemy.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none (item 3 wiring; change-list item 89)
@lld-synced v0.1
@status   built
@story    US-API01-011
@subtask  ST-API01-011-BE-06
"""
from typing import Any

from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine


def create_session_factory(url: str) -> Any:
    """Returns an async_sessionmaker; the engine connects lazily, so start-up does not need a live database."""
    return async_sessionmaker(create_async_engine(url, pool_pre_ping=True), expire_on_commit=False)
