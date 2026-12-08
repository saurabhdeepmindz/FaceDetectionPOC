"""
@file     apps/admin_api/routers/keys/test_keys_router.py
@module   Admin API
@description
  Tests of the key routes.
  In plain words: list, create and revoke for the tenant Administrator of one tenant; nobody else; no key or hash in a list; the whole key once.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN05-001, US-TEN05-002, US-TEN05-003
@subtask  ST-TEN05-001-BE-04
@contract C-TEN05-01
"""
import asyncio
import hashlib
import uuid

import httpx
from fastapi import FastAPI, Request

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.routers.keys import build_keys_router
from libs.api_keys import KeyConsoleService, KeyService, KeyStatusPolicy
from libs.cache import InMemoryCacheStore, KeyCacheService
from libs.common import FakeClock, Principal, SecureTokenService, UnauthorizedException
from tests.api.reset_app_kit import OneUnit
from tests.security.helpers.memory_key_repository import AuditCollector, MemoryKeyRepository

T1 = uuid.UUID("aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa")
T2 = uuid.UUID("bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb")
PEOPLE = {"admin": (20001, T1), "other_admin": (20001, T2), "viewer": (20002, T1), "super": (10001, None), "support": (10002, None)}


class Kit:
    def __init__(self):
        self.repo, self.audit, self.store = MemoryKeyRepository(), AuditCollector(), InMemoryCacheStore()
        self.cache = KeyCacheService(self.store)
        service = KeyService(self.repo, KeyStatusPolicy(), self.cache, self.audit, SecureTokenService(), FakeClock())
        keys = KeyConsoleService(OneUnit(), lambda s: (self.repo, service))

        async def principal_of(request: Request) -> Principal:
            who = PEOPLE.get(request.headers.get("X-Test-User", ""))
            if who is None:
                raise UnauthorizedException()
            return Principal(kind="user", subject_id="u-" + request.headers["X-Test-User"], tenant_id=None if who[1] is None else str(who[1]), role=who[0])

        self.app = FastAPI()
        ErrorPresenter.register(self.app)
        self.app.include_router(build_keys_router(keys, principal_of))

    def call(self, method, path, who=None, json=None):
        async def go():
            async with httpx.AsyncClient(transport=httpx.ASGITransport(app=self.app), base_url="http://t") as c:
                return await c.request(method, "/admin/v1/keys" + path, headers={} if who is None else {"X-Test-User": who}, json=json)
        return asyncio.run(go())

    def make(self, who="admin", label="Gate terminal", scopes=("enroll", "recognize")):
        r = self.call("POST", "", who, {"label": label, "scopes": list(scopes)})
        assert r.status_code == 201, r.text
        return r.json()


class TestCreate:
    def test_the_whole_key_is_shown_once_and_only_its_hash_is_kept(self):
        """@tc TC-TEN05-002-J10"""
        k = Kit()
        r = k.call("POST", "", "admin", {"label": " Gate terminal ", "scopes": ["recognize", "enroll"]})
        assert r.status_code == 201 and r.headers["cache-control"] == "no-store"
        body = r.json()
        assert set(body) == {"key_id", "key", "label", "scopes"} and body["label"] == "Gate terminal" and body["scopes"] == ["enroll", "recognize"]
        assert body["key"].startswith(body["key_id"] + ".") and body["key_id"].startswith("fdk_")
        row = k.repo.rows[body["key_id"]]
        assert row.tenant_id == T1 and row.key_hash == hashlib.sha256(body["key"].encode()).hexdigest() and row.status == "active"
        assert body["key"] not in str(k.audit.entries) and k.audit.entries[0]["action"].value == "key_create"

    def test_a_bad_name_or_scope_is_400_and_makes_nothing(self):
        """@tc TC-TEN05-002-E10"""
        k = Kit()
        for body in ({"label": "", "scopes": ["enroll"]}, {"label": "x" * 101, "scopes": ["enroll"]}, {"label": "<b>x</b>", "scopes": ["enroll"]}, {"label": "a\nb", "scopes": ["enroll"]},
                     {"label": "ok", "scopes": []}, {"label": "ok", "scopes": ["admin"]}, {"label": "ok", "scopes": ["enroll"], "tenant_id": str(T2)}, {"label": 5, "scopes": ["enroll"]}, {"label": "ok"}):
            assert k.call("POST", "", "admin", body).status_code in (400, 422), body
        assert k.repo.rows == {}

    def test_only_a_tenant_administrator_may_make_one(self):
        """@tc TC-TEN05-002-S10"""
        k = Kit()
        for who in ("viewer", "super", "support"):
            assert k.call("POST", "", who, {"label": "x", "scopes": ["enroll"]}).status_code == 403
        assert k.call("POST", "", None, {"label": "x", "scopes": ["enroll"]}).status_code == 401 and k.repo.rows == {}


class TestList:
    def test_the_list_holds_the_own_tenants_keys_without_a_key_or_a_hash(self):
        """@tc TC-TEN05-001-J10"""
        k = Kit()
        first, second = k.make(label="One"), k.make(label="Two")
        k.make("other_admin", "Not yours")
        r = k.call("GET", "", "admin")
        assert r.status_code == 200 and r.headers["cache-control"] == "no-store"
        items = r.json()["items"]
        assert [i["label"] for i in items] == ["Two", "One"] and [i["key_id"] for i in items] == [second["key_id"], first["key_id"]]
        assert all(set(i) == {"key_id", "label", "scopes", "status", "created_at", "last_used_at", "revoked_at"} and i["status"] == "active" for i in items)
        assert first["key"] not in r.text and "key_hash" not in r.text

    def test_nobody_else_reads_the_list(self):
        """@tc TC-TEN05-001-S10"""
        k = Kit()
        k.make()
        for who in ("viewer", "super", "support"):
            assert k.call("GET", "", who).status_code == 403
        assert k.call("GET", "").status_code == 401


class TestRevoke:
    def test_revoke_ends_the_key_drops_it_from_the_cache_and_audits_it(self):
        """@tc TC-TEN05-003-J10"""
        k = Kit()
        made = k.make()
        k.cache.put(made["key_id"], {"key_hash": "x", "tenant_id": str(T1), "status": "active", "scopes": []})
        r = k.call("POST", f"/{made['key_id']}/revoke", "admin")
        assert r.status_code == 200 and r.json() == {"revoked": True}
        assert k.repo.rows[made["key_id"]].status == "revoked" and k.cache.get(made["key_id"]) is None
        assert [e["action"].value for e in k.audit.entries] == ["key_create", "key_revoke"]
        assert k.call("GET", "", "admin").json()["items"][0]["status"] == "revoked"
        assert k.call("POST", f"/{made['key_id']}/revoke", "admin").status_code == 409

    def test_another_tenants_key_and_an_unknown_key_get_the_same_403(self):
        """@tc TC-TEN05-003-S10"""
        k = Kit()
        theirs = k.make("other_admin")
        a = k.call("POST", f"/{theirs['key_id']}/revoke", "admin")
        b = k.call("POST", "/fdk_doesnotexist0000/revoke", "admin")
        assert a.status_code == b.status_code == 403 and a.json()["error"] == b.json()["error"]
        assert k.repo.rows[theirs["key_id"]].status == "active"

    def test_nobody_else_revokes_and_a_malformed_id_is_400(self):
        """@tc TC-TEN05-003-E10"""
        k = Kit()
        made = k.make()
        for who in ("viewer", "super", "support"):
            assert k.call("POST", f"/{made['key_id']}/revoke", who).status_code == 403
        assert k.call("POST", f"/{made['key_id']}/revoke").status_code == 401
        assert k.call("POST", "/not-a-key/revoke", "admin").status_code in (400, 422)
        assert k.repo.rows[made["key_id"]].status == "active"
