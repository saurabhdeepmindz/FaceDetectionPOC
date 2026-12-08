"""
@file     libs/api_keys/services/test_key_verification_service.py
@module   Session and credentials
@description
  Unit tests of KeyVerificationService.
  In plain words: a good key gives a principal; every bad key gives the same refusal.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/api_keys/services/test_key_verification_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-013, US-SEC01-001
@subtask  ST-SEC01-013-BE-04
"""
import asyncio
import hashlib

import pytest

from libs.api_keys.services.key_verification_service import KeyVerificationService
from libs.common import UnauthorizedException

KEY_ID = "kid_test_001"
SECRET = "synthetic-secret-value-for-tests"
RAW = f"{KEY_ID}.{SECRET}"


class FakeLookup:
    def __init__(self, record):
        self.record = record
        self.asked = []

    async def find_by_key_id(self, key_id):
        self.asked.append(key_id)
        return self.record


def _record(status="active", raw=RAW):
    return {"key_hash": hashlib.sha256(raw.encode()).hexdigest(), "tenant_id": "t-1",
            "status": status, "scopes": ["faces:read"]}


def _verify(record, raw):
    lookup = FakeLookup(record)
    return asyncio.run(KeyVerificationService(lookup).verify(raw)), lookup


class TestKeyVerificationService:
    """
    @class TestKeyVerificationService
    @story US-SEC01-013, US-SEC01-001
    @subtask ST-SEC01-013-BE-04
    In plain words: the tests of this piece.
    """

    def test_good_key_gives_key_principal_of_its_tenant(self):
        """
        @tc -
        @story US-SEC01-013, US-SEC01-001
        In plain words: a right key returns a key principal with the key's own tenant and scopes.
        """
        principal, _ = _verify(_record(), RAW)
        assert principal.is_key() and principal.tenant_id == "t-1"
        assert principal.subject_id == KEY_ID and principal.has_scope("faces:read")

    @pytest.mark.parametrize("raw", ["", "nodot", ".secret", "kid.", "kid x.secret", None, 5, "a.b.c"])
    def test_malformed_value_is_refused_without_lookup(self, raw):
        """
        @tc -
        @story US-SEC01-013, US-SEC01-001
        In plain words: a value that is not `key_id.secret` is refused the same way as a wrong key.
        """
        lookup = FakeLookup(_record())
        with pytest.raises(UnauthorizedException):
            asyncio.run(KeyVerificationService(lookup).verify(raw))
        assert lookup.asked == []

    def test_wrong_secret_unknown_key_and_revoked_key_look_the_same(self):
        """
        @tc -
        @story US-SEC01-013, US-SEC01-001
        In plain words: the caller cannot tell which of the three reasons applied.
        """
        cases = [(_record(), f"{KEY_ID}.wrong"), (None, RAW), (_record("revoked"), RAW)]
        seen = set()
        for record, raw in cases:
            with pytest.raises(UnauthorizedException) as err:
                _verify(record, raw)
            seen.add((err.value.code, err.value.http_status, str(err.value)))
        assert len(seen) == 1

    def test_unknown_key_id_still_does_a_dummy_compare(self, monkeypatch):
        """
        @tc -
        @story US-SEC01-013, US-SEC01-001
        In plain words: a missing key costs the same compare as a present one (no timing leak).
        """
        import libs.api_keys.services.key_verification_service as mod
        calls = []
        real = mod.hmac.compare_digest
        monkeypatch.setattr(mod.hmac, "compare_digest", lambda a, b: calls.append(1) or real(a, b))
        with pytest.raises(UnauthorizedException):
            _verify(None, RAW)
        assert calls

    def test_compare_is_constant_time_call(self, monkeypatch):
        """
        @tc -
        @story US-SEC01-013, US-SEC01-001
        In plain words: the hash compare goes through hmac.compare_digest.
        """
        import libs.api_keys.services.key_verification_service as mod
        calls = []
        real = mod.hmac.compare_digest
        monkeypatch.setattr(mod.hmac, "compare_digest", lambda a, b: calls.append(1) or real(a, b))
        _verify(_record(), RAW)
        assert calls

    def test_refusal_carries_no_secret(self):
        """
        @tc -
        @story US-SEC01-013, US-SEC01-001
        In plain words: the refusal text and reason never hold the key.
        """
        with pytest.raises(UnauthorizedException) as err:
            _verify(None, RAW)
        assert SECRET not in str(err.value) and SECRET not in (err.value.reason or "")
