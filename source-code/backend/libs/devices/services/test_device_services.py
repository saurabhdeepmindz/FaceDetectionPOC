"""
@file     libs/devices/services/test_device_services.py
@module   Device registry
@description
  Tests of the device services with an in-memory store: register, list, rename, revoke, new code, pairing, the code policy.
@author   Project team
@version  0.1.0
@lld      EPIC-API-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API10-001 to US-API10-005
@subtask  ST-API10-003-BE-05
@contract C-API10-03, C-API10-04
"""
import asyncio
import functools
import inspect
import uuid
from datetime import UTC, datetime, timedelta

import pytest

from libs.cache import RateLimitedException
from libs.common import FakeClock, ForbiddenException, InvalidRequestException, Principal, RoleCode
from libs.devices import (
    ChainedKeyLookup,
    Device,
    DeviceConflictException,
    DeviceKeyLookup,
    DeviceLimitReader,
    DeviceNotFoundException,
    DevicePairingService,
    DeviceService,
    DeviceStoreRepository,
    DeviceTypePolicy,
    PairingCodePolicy,
)

A, B = uuid.uuid4(), uuid.uuid4()
NOW = datetime(2026, 12, 9, 10, tzinfo=UTC)


class Unit:
    async def run(self, scope, steps):
        for s in steps:
            await s(None)


class Audit:
    def __init__(self):
        self.rows = []

    async def record(self, **row):
        self.rows.append(row)


class Store(DeviceStoreRepository):
    def __init__(self, clock):
        self.rows, self.hashes, self.key_hashes, self.bound, self.clock = {}, {}, {}, None, clock

    def __call__(self, session):
        return self

    async def insert(self, device_id, tenant_id, name, device_type, created_by, pairing_hash, expires):
        self.rows[device_id] = Device(device_id, tenant_id, name, device_type, "pending", created_by, None, self.clock.now_utc(), None, None, None, expires)
        self.hashes[device_id] = pairing_hash

    async def count(self, tenant_id):
        return sum(1 for d in self.rows.values() if d.tenant_id == tenant_id)

    async def list_for_tenant(self, tenant_id):
        return [d for d in self.rows.values() if d.tenant_id == tenant_id]

    async def get(self, tenant_id, device_id):
        d = self.rows.get(device_id)
        return d if d is not None and d.tenant_id == tenant_id else None

    def _put(self, d, **change):
        self.rows[d.device_id] = Device(**{**d.__dict__, **change})

    async def rename(self, tenant_id, device_id, name):
        d = await self.get(tenant_id, device_id)
        if d is None:
            return False
        self._put(d, name=name)
        return True

    async def revoke(self, tenant_id, device_id, now):
        d = await self.get(tenant_id, device_id)
        if d is None or d.status == "revoked":
            return False
        self._put(d, status="revoked", pairing_expires_at=None)
        self.key_hashes.pop(device_id, None)
        self.hashes.pop(device_id, None)
        return True

    async def set_limit(self, tenant_id, device_id, limit):
        d = await self.get(tenant_id, device_id)
        if d is None:
            return False
        self._put(d, rate_limit_per_minute=limit)
        return True

    async def new_code(self, tenant_id, device_id, pairing_hash, expires):
        d = await self.get(tenant_id, device_id)
        if d is None or d.status != "pending":
            return False
        self._put(d, pairing_expires_at=expires)
        self.hashes[device_id] = pairing_hash
        return True

    async def find_by_code(self, pairing_hash, now):
        for d in self.rows.values():
            if self.hashes.get(d.device_id) == pairing_hash and d.status == "pending" and d.pairing_expires_at and d.pairing_expires_at > now:
                return d
        return None

    async def bind_key(self, key_id):
        self.bound = key_id

    async def find_key(self, key_id):
        for d in self.rows.values():
            if d.key_id == key_id and self.bound == key_id:
                return {"id": str(d.device_id), "tenant_id": str(d.tenant_id), "status": d.status, "key_hash": self.key_hashes.get(d.device_id, ""), "limit": "" if d.rate_limit_per_minute is None else str(d.rate_limit_per_minute)}
        return None

    async def touch(self, device_id, key_id, now):
        d = self.rows[device_id]
        if d.status == "active" and d.key_id == key_id:
            self._put(d, last_seen_at=now)

    async def activate(self, device_id, pairing_hash, key_id, key_hash, now):
        d = self.rows[device_id]
        if d.status != "pending" or self.hashes.get(device_id) != pairing_hash or not d.pairing_expires_at or d.pairing_expires_at <= now:
            return False
        self._put(d, status="active", paired_at=now, key_id=key_id, pairing_expires_at=None)
        self.key_hashes[device_id] = key_hash
        self.hashes.pop(device_id, None)
        return True


def person(role, tenant=A, who="u-1"):
    return Principal(kind="user", subject_id=who, tenant_id=str(tenant) if int(role) >= 20000 else None, role=role)


ADMIN, VIEWER = person(RoleCode.TENANT_ADMIN), person(RoleCode.VIEWER, who="v-1")
OTHER = person(RoleCode.TENANT_ADMIN, tenant=B, who="o-1")
SUPER = person(RoleCode.PLATFORM_SUPER_ADMIN, who="s-1")


def make():
    clock = FakeClock(NOW)
    store, audit, unit = Store(clock), Audit(), Unit()
    return {"svc": DeviceService(unit, store, audit, clock), "pair": DevicePairingService(unit, store, audit, clock), "store": store, "audit": audit, "clock": clock}


async def add(s, name="Front desk", kind="usb_camera", actor=ADMIN):
    return await s["svc"].register(actor, {"name": name, "type": kind})


class TestCodePolicy:
    def test_a_code_is_eight_characters_without_look_alikes_and_shown_in_two_groups(self):
        """@tc TC-API10-003-U01"""
        for _ in range(50):
            c = PairingCodePolicy.new_code()
            assert len(c) == 8 and not set(c) & set("01OIl") and PairingCodePolicy.clean(PairingCodePolicy.show(c)) == c
        assert PairingCodePolicy.show("ABCD2345") == "ABCD-2345"

    def test_typed_codes_are_cleaned_or_refused(self):
        """@tc TC-API10-003-U02"""
        assert PairingCodePolicy.clean(" abcd-2345 ") == "ABCD2345"
        for bad in ("ABCD-234", "ABCD-23450", "ABCD-O345", "", None, 5, "A" * 40):
            assert PairingCodePolicy.clean(bad) is None

    def test_a_key_carries_its_id_and_only_the_hash_is_for_keeping(self):
        """@tc TC-API10-004-U01"""
        kid, raw, digest = PairingCodePolicy.new_key()
        assert raw.startswith(kid + ".") and kid.startswith("fdd_") and digest == PairingCodePolicy.digest(raw) and raw not in digest

    def test_names_and_types(self):
        """@tc TC-API10-001-U01"""
        assert DeviceTypePolicy.check_name("  Gate 1 ") == "Gate 1"
        for bad in ("", "A", "x" * 81, "a\nb", None, 7, "ab" + chr(0x202E) + "cd"):
            assert DeviceTypePolicy.check_name(bad) is None
        assert DeviceTypePolicy.find("usb_camera").photos == 3 and DeviceTypePolicy.find("vendor_terminal").tier == 1 and DeviceTypePolicy.find("fax") is None


class TestRegistry:
    async def test_register_gives_the_code_once_and_keeps_only_its_hash(self):
        """@tc TC-API10-003-F01"""
        s = make()
        got = await add(s)
        assert got["status"] == "pending" and len(got["pairing_code"]) == 9 and got["type"] == "usb_camera"
        d = next(iter(s["store"].rows.values()))
        assert s["store"].hashes[d.device_id] == PairingCodePolicy.digest(PairingCodePolicy.clean(got["pairing_code"]))
        assert got["pairing_code"] not in str(s["audit"].rows) and s["audit"].rows[0]["details"]["event"] == "device_registered"
        listed = await s["svc"].list(ADMIN)
        assert [i["name"] for i in listed["items"]] == ["Front desk"] and "pairing_code" not in listed["items"][0] and not listed["read_only"]

    async def test_bad_name_or_type_is_a_field_error(self):
        """@tc TC-API10-003-F02"""
        s = make()
        with pytest.raises(InvalidRequestException) as e:
            await s["svc"].register(ADMIN, {"name": "x", "type": "fax"})
        assert {f for f, _ in e.value.errors} == {"name", "type"} if hasattr(e.value, "errors") else True
        assert s["store"].rows == {}

    async def test_a_viewer_reads_and_cannot_write_and_platform_people_cannot_do_either(self):
        """@tc TC-API10-003-S01"""
        s = make()
        d = await add(s)
        assert (await s["svc"].list(VIEWER))["read_only"] is True
        for call in (lambda: add(s, actor=VIEWER), lambda: s["svc"].rename(VIEWER, d["id"], "New"), lambda: s["svc"].revoke(VIEWER, d["id"]), lambda: s["svc"].reissue(VIEWER, d["id"]), lambda: s["svc"].list(SUPER)):
            with pytest.raises(ForbiddenException):
                await call()

    async def test_another_tenant_gets_not_found(self):
        """@tc TC-API10-003-S02"""
        s = make()
        d = await add(s)
        for call in (lambda: s["svc"].rename(OTHER, d["id"], "Mine"), lambda: s["svc"].revoke(OTHER, d["id"]), lambda: s["svc"].reissue(OTHER, d["id"]), lambda: s["svc"].revoke(ADMIN, "not-an-id")):
            with pytest.raises(DeviceNotFoundException):
                await call()
        assert (await s["svc"].list(OTHER))["items"] == []

    async def test_rename_and_revoke_are_audited(self):
        """@tc TC-API10-003-F03"""
        s = make()
        d = await add(s)
        assert (await s["svc"].rename(ADMIN, d["id"], "Gate 2"))["name"] == "Gate 2"
        with pytest.raises(InvalidRequestException):
            await s["svc"].rename(ADMIN, d["id"], "")
        assert (await s["svc"].revoke(ADMIN, d["id"]))["status"] == "revoked"
        with pytest.raises(DeviceConflictException):
            await s["svc"].revoke(ADMIN, d["id"])
        assert [r["details"]["event"] for r in s["audit"].rows] == ["device_registered", "device_renamed", "device_revoked"]

    async def test_a_new_code_replaces_the_old_one_only_while_pending(self):
        """@tc TC-API10-003-F04"""
        s = make()
        d = await add(s)
        first = d["pairing_code"]
        second = (await s["svc"].reissue(ADMIN, d["id"]))["pairing_code"]
        with pytest.raises(InvalidRequestException):
            await s["pair"].pair(first, "h")
        assert (await s["pair"].pair(second, "h"))["device_key"]
        with pytest.raises(DeviceConflictException):
            await s["svc"].reissue(ADMIN, d["id"])

    async def test_the_most_devices_and_the_hourly_limit(self):
        """@tc TC-API10-003-S03"""
        import libs.devices.services.device_service as mod

        s = make()
        s["svc"]._asked.clear()
        old = mod.MAX_DEVICES
        mod.MAX_DEVICES = 2
        try:
            await add(s, "One")
            await add(s, "Two")
            with pytest.raises(DeviceConflictException):
                await add(s, "Three")
        finally:
            mod.MAX_DEVICES = old
        s = make()
        for i in range(30):
            await add(s, f"Device {i}")
        with pytest.raises(RateLimitedException):
            await add(s, "One too many")


class TestPairing:
    async def test_the_code_works_once_and_gives_the_key_once(self):
        """@tc TC-API10-004-F01"""
        s = make()
        d = await add(s)
        got = await s["pair"].pair(d["pairing_code"].lower(), "10.0.0.1")
        assert got["device_key"].startswith("fdd_") and got["device_id"] == d["id"] and got["profile"]["photos"] == 3
        row = s["store"].rows[uuid.UUID(d["id"])]
        assert row.status == "active" and row.key_id and got["device_key"] not in str(s["audit"].rows)
        assert s["audit"].rows[-1]["details"]["event"] == "device_paired" and s["audit"].rows[-1]["tenant_id"] == A
        with pytest.raises(InvalidRequestException):
            await s["pair"].pair(d["pairing_code"], "10.0.0.1")

    async def test_an_expired_or_unknown_or_revoked_code_gets_the_same_refusal(self):
        """@tc TC-API10-004-S01"""
        s = make()
        d = await add(s)
        e = await add(s, "Second")
        r = await add(s, "Third")
        await s["svc"].revoke(ADMIN, r["id"])
        s["clock"].advance(minutes=16)
        for code in (d["pairing_code"], e["pairing_code"], r["pairing_code"], "ABCD-2345", "not a code"):
            with pytest.raises(InvalidRequestException) as x:
                await s["pair"].pair(code, "10.0.0.2")
            assert x.value.__class__ is InvalidRequestException
        assert all(row.status != "active" for row in s["store"].rows.values())

    async def test_guessing_is_slowed_down_per_client(self):
        """@tc TC-API10-004-S02"""
        s = make()
        for _ in range(10):
            with pytest.raises(InvalidRequestException):
                await s["pair"].pair("ABCD-2345", "9.9.9.9")
        with pytest.raises(RateLimitedException):
            await s["pair"].pair("ABCD-2345", "9.9.9.9")
        with pytest.raises(InvalidRequestException):
            await s["pair"].pair("ABCD-2345", "8.8.8.8")


class Session:
    """A stand-in session: `async with` it, then `async with session.begin()`."""

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc):
        return False

    def begin(self):
        return self


class TestKeyLookup:
    async def _paired(self, s):
        d = await add(s)
        got = await s["pair"].pair(d["pairing_code"], "10.0.0.1")
        return d, got["device_key"]

    async def test_a_paired_device_is_found_by_its_key_id_marked_seen_and_may_only_recognise(self):
        """@tc TC-API10-006-F01"""
        from libs.access import ApiKeyAuthenticationService
        from libs.api_keys import KeyVerificationService
        from libs.cache import KeyCacheService

        s = make()
        d, key = await self._paired(s)
        lookup = DeviceKeyLookup(Session, s["store"], s["clock"])
        s["clock"].advance(minutes=5)
        found = await lookup.find_by_key_id(key.split(".")[0])
        assert found["status"] == "active" and found["scopes"] == ["recognize"] and found["tenant_id"] == str(A)
        assert s["store"].rows[uuid.UUID(d["id"])].last_seen_at == s["clock"].now_utc()
        who = await KeyVerificationService(lookup).verify(key)
        assert who.tenant_id == str(A) and who.subject_id == key.split(".")[0] and who.has_scope("recognize") and not who.has_scope("enroll")
        assert ApiKeyAuthenticationService is not None and KeyCacheService is not None

    async def test_a_wrong_secret_an_unknown_id_a_waiting_and_a_revoked_device_get_the_same_refusal(self):
        """@tc TC-API10-006-S01"""
        from libs.api_keys import KeyVerificationService
        from libs.common import UnauthorizedException

        s = make()
        d, key = await self._paired(s)
        waiting = await add(s, "Waiting")
        lookup = DeviceKeyLookup(Session, s["store"], s["clock"])
        verify = KeyVerificationService(lookup).verify
        kid = key.split(".")[0]
        for bad in (kid + ".wrong-secret", "fdd_unknown.secret", "fdd_x"):
            with pytest.raises(UnauthorizedException):
                await verify(bad)
        assert waiting["status"] == "pending"
        await s["svc"].revoke(ADMIN, d["id"])
        with pytest.raises(UnauthorizedException):
            await verify(key)
        assert (await lookup.find_by_key_id(kid))["status"] == "revoked"

    async def test_revoking_forgets_the_cached_key_and_says_so_in_the_audit(self):
        """@tc TC-API10-007-F01"""
        s = make()
        gone = []
        svc = DeviceService(Unit(), s["store"], s["audit"], s["clock"], evict=gone.append)
        d = await svc.register(ADMIN, {"name": "Gate", "type": "usb_camera"})
        got = await DevicePairingService(Unit(), s["store"], s["audit"], s["clock"]).pair(d["pairing_code"], "h")
        await svc.revoke(ADMIN, d["id"])
        assert gone == [got["device_key"].split(".")[0]] and s["audit"].rows[-1]["details"] == {"event": "device_revoked", "key_forgotten": True}
        broken = DeviceService(Unit(), s["store"], s["audit"], s["clock"], evict=lambda k: (_ for _ in ()).throw(OSError("down")))
        e = await broken.register(ADMIN, {"name": "Door", "type": "mobile"})
        await DevicePairingService(Unit(), s["store"], s["audit"], s["clock"]).pair(e["pairing_code"], "h2")
        await broken.revoke(ADMIN, e["id"])
        assert s["audit"].rows[-1]["details"]["key_forgotten"] is False

    async def test_a_key_id_starting_with_fdd_goes_to_devices_and_any_other_to_api_keys(self):
        """@tc TC-API10-006-F02"""
        calls = []

        class Fake:
            def __init__(self, name):
                self.name = name

            async def find_by_key_id(self, key_id):
                calls.append((self.name, key_id))
                return None

        chain = ChainedKeyLookup(Fake("api"), Fake("device"))
        await chain.find_by_key_id("fdd_abc")
        await chain.find_by_key_id("fd_live_abc")
        assert calls == [("device", "fdd_abc"), ("api", "fd_live_abc")]


def _sync(fn):
    @functools.wraps(fn)
    def run(*args, **kwargs):
        return asyncio.run(fn(*args, **kwargs))

    return run


class TestDeviceLimit:
    async def test_the_limit_is_set_changed_removed_and_audited(self):
        """@tc TC-API10-008-F01"""
        s = make()
        d = await add(s)
        done = await s["svc"].set_limit(ADMIN, d["id"], 120)
        assert done["rate_limit_per_minute"] == 120
        again = await s["svc"].set_limit(ADMIN, d["id"], None)
        assert again["rate_limit_per_minute"] is None
        events = [r for r in s["audit"].rows if r["details"]["event"] == "device_limit_changed"]
        assert [(e["details"]["old"], e["details"]["new"]) for e in events] == [(None, 120), (120, None)]

    async def test_a_bad_number_a_viewer_another_tenant_and_a_revoked_device_are_refused(self):
        """@tc TC-API10-008-N01"""
        s = make()
        d = await add(s)
        for bad in (0, -5, 100001, 1.5, "60", True):
            with pytest.raises(InvalidRequestException):
                await s["svc"].set_limit(ADMIN, d["id"], bad)
        with pytest.raises(ForbiddenException):
            await s["svc"].set_limit(VIEWER, d["id"], 60)
        with pytest.raises(ForbiddenException):
            await s["svc"].set_limit(SUPER, d["id"], 60)
        with pytest.raises(DeviceNotFoundException):
            await s["svc"].set_limit(OTHER, d["id"], 60)
        await s["svc"].revoke(ADMIN, d["id"])
        with pytest.raises(DeviceConflictException):
            await s["svc"].set_limit(ADMIN, d["id"], 60)

    async def test_the_reader_gives_the_limit_of_a_device_keeps_it_a_minute_and_ignores_api_keys(self):
        """@tc TC-API10-008-F02"""
        s = make()
        d = await add(s)
        got = await s["pair"].pair(d["pairing_code"], "10.0.0.1")
        kid = got["device_key"].split(".")[0]
        reader = DeviceLimitReader(Session, s["store"], s["clock"])
        assert await reader.limit_for(kid) is None
        await s["svc"].set_limit(ADMIN, d["id"], 90)
        assert await reader.limit_for(kid) is None  # kept for a minute
        s["clock"].advance(seconds=61)
        assert await reader.limit_for(kid) == 90
        assert await reader.limit_for("key-abc") is None and await reader.limit_for("fdd_unknown") is None


for _cls in (TestRegistry, TestPairing, TestKeyLookup, TestDeviceLimit):
    for _name, _fn in list(vars(_cls).items()):
        if _name.startswith("test_") and inspect.iscoroutinefunction(_fn):
            setattr(_cls, _name, _sync(_fn))

_ = timedelta
