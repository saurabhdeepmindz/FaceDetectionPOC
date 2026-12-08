"""
@file     libs/api_keys/services/test_key_service.py
@module   Session and credentials
@description
  Tests of KeyService.
  In plain words: create returns the key once and keeps only its hash; revoke is checked, saved, evicted and audited.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/api_keys/services/test_key_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-013, US-SEC01-009
@subtask  ST-SEC01-013-BE-03
"""

import asyncio
import hashlib
import json
import uuid

import pytest

from libs.api_keys.policies.key_status_policy import KeyStatusPolicy
from libs.api_keys.services.key_service import KeyService
from libs.api_keys.services.key_verification_service import KeyVerificationService
from libs.cache import InMemoryCacheStore, KeyCacheService
from libs.common import (
    KIND_USER,
    ConflictException,
    FakeClock,
    ForbiddenException,
    InvalidRequestException,
    Principal,
    RoleCode,
    SecureTokenService,
    UnauthorizedException,
)
from tests.security.helpers.memory_key_repository import AuditCollector, MemoryKeyRepository

TENANT = uuid.UUID("11111111-1111-4111-8111-111111111111")
OTHER = uuid.UUID("22222222-2222-4222-8222-222222222222")
ADMIN = Principal(kind=KIND_USER, subject_id="admin-1", tenant_id=str(TENANT), role=RoleCode.TENANT_ADMIN)


def _run(coro):
    return asyncio.run(coro)


def _kit():
    repo, audit, store = MemoryKeyRepository(), AuditCollector(), InMemoryCacheStore()
    cache = KeyCacheService(store)
    return KeyService(repo, KeyStatusPolicy(), cache, audit, SecureTokenService(), FakeClock()), repo, audit, cache


class TestKeyService:
    """
    @class TestKeyService
    @story US-SEC01-013, US-SEC01-009
    @subtask ST-SEC01-013-BE-03
    In plain words: the unit tests of the key service.
    """

    def test_tc_sec01_013_s01(self):
        """
        @tc TC-SEC01-013-S01
        @story US-SEC01-013
        @ac AC-SEC01-013-01
        In plain words: the key is returned once; the stored row holds only its SHA-256; the audit entry has no secret.
        """
        service, repo, audit, _ = _kit()
        made = _run(service.create(ADMIN, "front door", ["verify", "enroll"]))
        key_id, secret = made["key"].split(".")
        row = repo.rows[key_id]
        assert row.key_hash == hashlib.sha256(made["key"].encode()).hexdigest() and row.tenant_id == TENANT and row.status == "active"
        assert secret not in repr(vars(row)) and made["key"] not in repr(vars(row))
        assert len(audit.entries) == 1 and audit.entries[0]["action"] == "key_create" and audit.entries[0]["target"] == key_id
        assert secret not in json.dumps(audit.entries, default=str)

    def test_every_key_is_different_and_long_enough(self):
        service, repo, _, _ = _kit()
        keys = {_run(service.create(ADMIN, None, []))["key"] for _ in range(50)}
        assert len(keys) == 50 and len(repo.rows) == 50
        assert all(len(k.split(".")[1]) >= 43 and k.startswith("fdk_") for k in keys)

    def test_a_made_key_verifies_and_a_revoked_one_does_not(self):
        service, repo, audit, _ = _kit()
        made = _run(service.create(ADMIN, "k", ["verify"]))
        verifier = KeyVerificationService(repo)
        assert _run(verifier.verify(made["key"])).tenant_id == str(TENANT)
        _run(service.revoke(ADMIN, made["key_id"]))
        with pytest.raises(UnauthorizedException):
            _run(verifier.verify(made["key"]))
        assert [e["action"] for e in audit.entries] == ["key_create", "key_revoke"] and repo.rows[made["key_id"]].revoked_at is not None

    def test_revoke_drops_the_cache_entry_at_once(self):
        service, _, _, cache = _kit()
        made = _run(service.create(ADMIN, "k", []))
        cache.put(made["key_id"], {"tenant_id": str(TENANT)})
        assert cache.get(made["key_id"]) is not None
        _run(service.revoke(ADMIN, made["key_id"]))
        assert cache.get(made["key_id"]) is None

    def test_a_second_revoke_is_a_conflict_and_writes_no_entry(self):
        service, _, audit, _ = _kit()
        made = _run(service.create(ADMIN, "k", []))
        _run(service.revoke(ADMIN, made["key_id"]))
        with pytest.raises(ConflictException):
            _run(service.revoke(ADMIN, made["key_id"]))
        assert len(audit.entries) == 2

    def test_unknown_and_other_tenant_keys_give_the_same_refusal(self):
        service, repo, audit, _ = _kit()
        made = _run(service.create(ADMIN, "k", []))
        stranger = Principal(kind=KIND_USER, subject_id="x", tenant_id=str(OTHER), role=RoleCode.TENANT_ADMIN)
        for who, key_id in ((stranger, made["key_id"]), (ADMIN, "fdk_nosuchkey"), (ADMIN, 5), (ADMIN, None)):
            with pytest.raises(ForbiddenException):
                _run(service.revoke(who, key_id))
        assert repo.rows[made["key_id"]].status == "active" and len(audit.entries) == 1

    def test_an_actor_without_a_tenant_cannot_make_or_revoke(self):
        service, _, _, _ = _kit()
        nobody = Principal(kind=KIND_USER, subject_id="p", tenant_id=None, role=RoleCode.TENANT_ADMIN)
        with pytest.raises(ForbiddenException):
            _run(service.create(nobody, "k", []))
        with pytest.raises(ForbiddenException):
            _run(service.revoke(nobody, "fdk_x"))

    @pytest.mark.parametrize("label,scopes", [("", []), ("  ", []), ("x" * 101, []), (5, []), ("k", ["Bad Scope"]), ("k", [5]), ("k", ["a"] * 21), ("k", ["../x"])])
    def test_bad_label_or_scopes_are_400_and_nothing_is_stored(self, label, scopes):
        service, repo, audit, _ = _kit()
        with pytest.raises(InvalidRequestException):
            _run(service.create(ADMIN, label, scopes))
        assert not repo.rows and not audit.entries

    def test_scopes_are_sorted_and_unique(self):
        service, _, _, _ = _kit()
        assert _run(service.create(ADMIN, "k", ["verify", "enroll", "verify"]))["scopes"] == ["enroll", "verify"]
