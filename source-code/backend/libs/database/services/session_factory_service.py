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
import ssl
from typing import Any

from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine


def tls_context_of(mode: str | None, ca_file: str | None = None) -> ssl.SSLContext | None:
    """
    The TLS context for the database link, or None when the mode leaves the driver default (None or prefer).
    require encrypts without checking the server; verify-ca checks the chain; verify-full checks the chain and the host name.
    """
    if mode in (None, "prefer"):
        return None
    context = ssl.create_default_context(cafile=ca_file)
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    if mode == "require":
        context.check_hostname, context.verify_mode = False, ssl.CERT_NONE
    elif mode == "verify-ca":
        context.check_hostname = False
    return context


def create_session_factory(url: str, ssl_mode: str | None = None, ca_file: str | None = None) -> Any:
    """Returns an async_sessionmaker; the engine connects lazily, so start-up does not need a live database. The TLS mode is applied to every connection."""
    context = tls_context_of(ssl_mode, ca_file)
    args = {"connect_args": {"ssl": context}} if context is not None else {}
    return async_sessionmaker(create_async_engine(url, pool_pre_ping=True, **args), expire_on_commit=False)
