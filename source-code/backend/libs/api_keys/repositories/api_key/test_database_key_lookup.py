"""
@file     libs/api_keys/repositories/api_key/test_database_key_lookup.py
@module   Session and credentials
@description  Tests of the key lookup on the api_keys table with a fake session.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-SEC01-001
@subtask  ST-SEC01-013-BE-04
"""
import asyncio
import uuid

from libs.api_keys.repositories.api_key import database as db

TENANT = uuid.uuid4()


class Row:
    key_hash, status, scopes, tenant_id = "ab" * 32, "active", ["enroll"], TENANT


class FakeSession:
    def __init__(self, row):
        self.row = row

    async def __aenter__(self):
        return self

    async def __aexit__(self, *a):
        return False


def lookup(row, monkeypatch):
    async def get(self, key_id):
        return row

    monkeypatch.setattr(db.ApiKeyDatabaseRepository, "get_by_key_id", get)
    return db.DatabaseKeyLookup(lambda: FakeSession(row))


class TestDatabaseKeyLookup:
    def test_returns_hash_tenant_status_scopes(self, monkeypatch):
        """@tc TC-SEC01-001-P01"""
        got = asyncio.run(lookup(Row, monkeypatch).find_by_key_id("k1"))
        assert got == {"key_hash": "ab" * 32, "tenant_id": str(TENANT), "status": "active", "scopes": ["enroll"]}

    def test_unknown_key_is_none(self, monkeypatch):
        """@tc TC-SEC01-001-S01"""
        assert asyncio.run(lookup(None, monkeypatch).find_by_key_id("nope")) is None
