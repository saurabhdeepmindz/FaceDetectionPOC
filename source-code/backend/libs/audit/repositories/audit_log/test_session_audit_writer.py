"""
@file     libs/audit/repositories/audit_log/test_session_audit_writer.py
@module   Platform audit
@description  Tests of the request-path audit writer with a fake session.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-02
"""
import asyncio
import uuid

import pytest

from config.security_settings import SecuritySettings
from libs.audit import AuditAction, AuditChainService, SessionAuditWriter
from libs.common import ClockService

TENANT = uuid.uuid4()


class FakeSession:
    def __init__(self, fail=False):
        self.added, self.bound, self.fail = [], [], fail

    async def __aenter__(self):
        return self

    async def __aexit__(self, *a):
        return False

    def begin(self):
        return self

    async def execute(self, statement, params=None):
        if self.fail:
            raise ConnectionError("db down")
        if params is None:  # the row number from the sequence
            return type("R", (), {"scalar_one": lambda self: 7})()
        self.bound.append(params)

    def add(self, entry):
        self.added.append(entry)

    async def flush(self):
        return None


def writer(session):
    chain = AuditChainService(SecuritySettings(environment="test", audit_hmac_key="k" * 32))
    return SessionAuditWriter(lambda: session, chain, ClockService())


class TestSessionAuditWriter:
    def test_writes_one_signed_entry_and_binds_the_tenant(self):
        """@tc TC-SEC01-018-P01"""
        s = FakeSession()
        asyncio.run(writer(s).record("key-1", next(iter(AuditAction)), "t", "refused", TENANT, {"reason": "x"}))
        assert s.bound == [{"t": str(TENANT)}] and len(s.added) == 1 and s.added[0].row_mac and s.added[0].id == 7

    def test_a_failure_is_raised(self):
        """@tc TC-SEC01-018-S01"""
        with pytest.raises(ConnectionError):
            asyncio.run(writer(FakeSession(True)).record("k", next(iter(AuditAction)), "t", "refused", TENANT))
