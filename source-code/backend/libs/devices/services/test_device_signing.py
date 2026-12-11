"""
@file     libs/devices/services/test_device_signing.py
@module   Device registry
@description
  Tests of the signed-request credential of a paired device.
  In plain words: a good signature gives the device's principal; a wrong, changed, old, repeated or revoked call is refused with the same answer.
@author   Project team
@version  0.1.0
@lld      EPIC-API-10
@pseudo-source none (R121)
@lld-synced v0.1
@status   built
@story    US-API10-009
@subtask  ST-API10-009-BE-01
"""
import asyncio
from datetime import UTC, datetime

import pytest

from libs.common import UnauthorizedException
from libs.devices import DeviceSigningService

KEY_ID = "fdd_abcDEF123"
NOW = datetime(2026, 12, 12, 9, 0, tzinfo=UTC)


class Clock:
    def __init__(self, now=NOW):
        self.now = now

    def now_utc(self):
        return self.now


class Lookup:
    def __init__(self, status="active"):
        self.status = status

    async def find_by_key_id(self, key_id):
        if key_id != KEY_ID:
            return None
        return {"key_hash": "x", "tenant_id": "t-1", "status": self.status, "scopes": ["recognize"]}


def _service(status="active", clock=None, secret=b"s" * 32):
    return DeviceSigningService(secret, Lookup(status), clock or Clock())


def _call(service, ts=None, body=b'{"a":1}', method="POST", path="/v1/faces/verify", key_id=KEY_ID, secret_of=None):
    stamp = int(NOW.timestamp()) if ts is None else ts
    signature = DeviceSigningService.sign((secret_of or service).secret_for(key_id), stamp, method, path, body)
    return asyncio.run(service.authenticate(key_id, str(stamp), signature, method, path, body))


class TestDeviceSigning:
    """
    @class TestDeviceSigning
    @story US-API10-009
    @subtask ST-API10-009-BE-01
    In plain words: the signed-request check of the device API.
    """

    def test_good_signature_gives_the_device_principal(self):
        """
        @tc TC-API10-009-P01
        @story US-API10-009
        In plain words: a device that signs with its own secret is let in with its tenant and the recognise scope only.
        """
        principal = _call(_service())
        assert principal.tenant_id == "t-1" and principal.subject_id == KEY_ID
        assert principal.scopes == frozenset({"recognize"})

    def test_secret_is_per_device_and_follows_the_server_key(self):
        """
        @tc TC-API10-009-P02
        @story US-API10-009
        In plain words: each device has its own secret; another server key gives another secret; the secret is not the audit key.
        """
        one, other = _service(), _service(secret=b"t" * 32)
        assert one.secret_for(KEY_ID) != one.secret_for("fdd_other")
        assert one.secret_for(KEY_ID) != other.secret_for(KEY_ID)
        assert one.secret_for(KEY_ID) != ("s" * 32)

    @pytest.mark.parametrize("change", ["body", "path", "method", "secret"])
    def test_changed_call_is_refused(self, change):
        """
        @tc TC-API10-009-S01
        @story US-API10-009
        In plain words: a signature does not carry over to another body, path, method or a wrong secret.
        """
        service = _service()
        signature = DeviceSigningService.sign("wrong" if change == "secret" else service.secret_for(KEY_ID), int(NOW.timestamp()), "POST", "/v1/faces/verify", b"{}")
        sent = {"body": (b"{x}", "POST", "/v1/faces/verify"), "path": (b"{}", "POST", "/v1/faces/enroll"),
                "method": (b"{}", "PUT", "/v1/faces/verify"), "secret": (b"{}", "POST", "/v1/faces/verify")}[change]
        with pytest.raises(UnauthorizedException):
            asyncio.run(service.authenticate(KEY_ID, str(int(NOW.timestamp())), signature, sent[1], sent[2], sent[0]))

    def test_old_and_future_calls_are_refused(self):
        """
        @tc TC-API10-009-S02
        @story US-API10-009
        In plain words: a call more than five minutes away from the server clock is refused, either way.
        """
        for shift in (-301, 301):
            with pytest.raises(UnauthorizedException):
                _call(_service(), ts=int(NOW.timestamp()) + shift)
        assert _call(_service(), ts=int(NOW.timestamp()) - 299).tenant_id == "t-1"

    def test_a_copied_call_is_refused(self):
        """
        @tc TC-API10-009-S03
        @story US-API10-009
        In plain words: the same signed call sent twice works once.
        """
        service = _service()
        _call(service)
        with pytest.raises(UnauthorizedException):
            _call(service)

    @pytest.mark.parametrize("status", ["revoked", "pending"])
    def test_a_device_that_is_not_active_is_refused(self, status):
        """
        @tc TC-API10-009-S04
        @story US-API10-009
        In plain words: a revoked or waiting device cannot sign in even with a good signature.
        """
        with pytest.raises(UnauthorizedException):
            _call(_service(status=status))

    def test_unknown_device_and_malformed_parts_get_the_same_refusal(self):
        """
        @tc TC-API10-009-S05
        @story US-API10-009
        In plain words: an unknown device, a key id of another kind, a short signature and a bad time all give one 401.
        """
        service = _service()
        with pytest.raises(UnauthorizedException):
            _call(service, key_id="fdd_unknown")
        for key_id, stamp, sig in [("abc", "1", "0" * 64), (KEY_ID, "x", "0" * 64), (KEY_ID, str(int(NOW.timestamp())), "short"), (None, "1", "0" * 64)]:
            with pytest.raises(UnauthorizedException) as raised:
                asyncio.run(service.authenticate(key_id, stamp, sig, "POST", "/p", b""))
            assert raised.value.code == "UNAUTHORIZED"

    def test_short_server_key_is_not_accepted(self):
        """
        @tc TC-API10-009-F01
        @story US-API10-009
        In plain words: a server key under 16 bytes stops the start instead of making weak signatures.
        """
        with pytest.raises(ValueError):
            DeviceSigningService(b"short", Lookup())
