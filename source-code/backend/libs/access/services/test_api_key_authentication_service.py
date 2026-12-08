"""
@file     libs/access/services/test_api_key_authentication_service.py
@module   Access control
@description
  ApiKeyAuthenticationService: key to Principal, with the 60 second identity cache.
  In plain words: a good key gives the key's tenant; a malformed, wrong, unknown or revoked key gives one refusal.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/access/services/test_api_key_authentication_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-001
@subtask  ST-SEC01-001-BE-03
"""

import asyncio
import hashlib

import pytest

from libs.access.services.api_key_authentication_service import ApiKeyAuthenticationService
from libs.api_keys import KeyVerificationService
from libs.cache import InMemoryCacheStore, KeyCacheService
from libs.common import UnauthorizedException

RAW = "keyid1." + "s" * 20  # synthetic test key
TENANT = "11111111-1111-4111-8111-111111111111"


class Lookup:
    """In-memory key table; counts the reads so a test can see the cache work."""

    def __init__(self, status="active"):
        self.reads = 0
        self.record = {"key_hash": hashlib.sha256(RAW.encode()).hexdigest(), "tenant_id": TENANT,
                       "status": status, "scopes": ["recognize"]}

    async def find_by_key_id(self, key_id):
        self.reads += 1
        return self.record if key_id == "keyid1" else None


def _service(lookup=None, store=None):
    lookup = lookup or Lookup()
    store = store or InMemoryCacheStore()
    return ApiKeyAuthenticationService(KeyVerificationService(lookup), KeyCacheService(store)), lookup, store


def _run(service, raw):
    return asyncio.run(service.authenticate(raw))


class TestApiKeyAuthenticationService:
    """
    @class TestApiKeyAuthenticationService
    @story US-SEC01-001
    @subtask ST-SEC01-001-BE-03
    In plain words: the key check gives the key's own tenant and one refusal for every wrong key.
    """

    def test_good_key_gives_key_principal_with_its_tenant(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: a good key returns a key principal for the key's tenant and scopes.
        """
        service, _, _ = _service()
        principal = _run(service, RAW)
        assert principal.is_key() and principal.tenant_id == TENANT
        assert principal.subject_id == "keyid1" and principal.has_scope("recognize")

    @pytest.mark.parametrize("raw", [None, "", "nodot", "a.b.c", "bad id.secret", "keyid1.", 42, "unknown1." + "x" * 8])
    def test_malformed_or_unknown_key_gets_the_same_refusal(self, raw):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: a malformed or unknown key is refused with the same error as a wrong one.
        """
        service, _, _ = _service()
        with pytest.raises(UnauthorizedException) as caught:
            _run(service, raw)
        assert caught.value.message == UnauthorizedException().message

    def test_wrong_secret_is_refused_also_from_the_cache(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: once the good key is cached, a different secret for the same key id is still refused.
        """
        service, _, _ = _service()
        _run(service, RAW)
        with pytest.raises(UnauthorizedException):
            _run(service, "keyid1." + "t" * 20)

    def test_second_call_is_served_from_the_cache(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: the key table is read once; the next call within 60 seconds uses the cache.
        """
        service, lookup, _ = _service()
        _run(service, RAW)
        _run(service, RAW)
        assert lookup.reads == 1

    def test_cache_expires_after_sixty_seconds(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: after the cache time limit the key table is read again.
        """
        service, lookup, store = _service()
        _run(service, RAW)
        store.now += 61
        _run(service, RAW)
        assert lookup.reads == 2

    def test_revoked_key_is_refused_after_the_cache_is_evicted(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: revoke evicts the cache entry, and the next call is refused at once.
        """
        service, lookup, store = _service()
        _run(service, RAW)
        lookup.record["status"] = "revoked"
        KeyCacheService(store).evict("keyid1")
        with pytest.raises(UnauthorizedException):
            _run(service, RAW)

    def test_a_cached_revoked_status_is_refused(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: a cached identity that says revoked is never accepted.
        """
        service, _, store = _service()
        KeyCacheService(store).put("keyid1", {"key_hash": hashlib.sha256(RAW.encode()).hexdigest(),
                                              "tenant_id": TENANT, "status": "revoked", "scopes": []})
        with pytest.raises(UnauthorizedException):
            _run(service, RAW)

    def test_cache_down_falls_back_to_the_key_table(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-02
        In plain words: a cache that is down does not break the check; the key table answers.
        """
        service, lookup, store = _service()
        store.fail = True
        assert _run(service, RAW).tenant_id == TENANT and lookup.reads == 1

    def test_cache_holds_no_raw_key(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: the cache entry never holds the raw key or its secret part.
        """
        service, _, store = _service()
        _run(service, RAW)
        assert all("s" * 20 not in value for value, _ in store._data.values())
