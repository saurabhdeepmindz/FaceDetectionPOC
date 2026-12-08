"""
@file     tests/security/test_sessions.py
@module   Session and credentials
@description
  Security test of AC-SEC-PLT-38 (TC-SEC01-015-S01) and the new-session part of AC-SEC-PLT-40 (TC-SEC01-015-S02): idle and old values refused, refresh values replaced, sign-out ends the session on the server, a fresh value at every sign-in.
  In plain words: a session dies when idle 15 minutes, its access value after 15 minutes, its refresh value after 8 hours or at sign-out; a refresh value is used once.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_sessions.py
@lld-synced v0.1
@status   built
@story    US-SEC01-015
@subtask  ST-SEC01-015-BE-06
"""
import asyncio
import hashlib
import uuid

import pytest

from libs.accounts.policies.session_time_policy import SessionTimePolicy
from libs.accounts.services.session_service import SessionService
from libs.common import FakeClock, SecureTokenService, UnauthorizedException
from tests.security.helpers.memory_session_repository import MemorySessionRepository

USER = uuid.UUID("77777777-7777-4777-8777-777777777777")
OTHER = uuid.UUID("88888888-8888-4888-8888-888888888888")


def _build():
    clock, repo = FakeClock(), MemorySessionRepository()
    return SessionService(repo, SecureTokenService(), SessionTimePolicy(), clock), repo, clock


def _run(coro):
    return asyncio.run(coro)


def _refused(coro):
    with pytest.raises(UnauthorizedException):
        _run(coro)


class TestSessions:
    """
    @class TestSessions
    @story US-SEC01-015
    @subtask ST-SEC01-015-BE-06
    @owasp A07 AC-SEC-PLT-38
    In plain words: the security tests of the session rules (TC-SEC01-015-S01, S02).
    """

    def test_idle_and_old_token_refused(self):
        """
        @tc TC-SEC01-015-S01
        @story US-SEC01-015
        @ac AC-SEC01-015-01
        In plain words: 15 minutes without a call ends the session; an access value older than 15 minutes is refused even if used.
        """
        service, _, clock = _build()
        idle = _run(service.create(USER))
        clock.advance(minutes=14, seconds=59)
        assert _run(service.validate(idle["access"])).user_id == USER
        clock.advance(minutes=15, seconds=1)  # a quiet 15 minutes since the last call
        _refused(service.validate(idle["access"]))

        busy = _run(service.create(OTHER))
        for _ in range(3):  # a call every 5 minutes keeps it from going idle
            clock.advance(minutes=5)
            _run(service.validate(busy["access"]))
        clock.advance(minutes=1)  # 16 minutes since sign-in, one since the last call: not idle, but the access value is too old
        _refused(service.validate(busy["access"]))

    def test_an_access_value_with_no_valid_refresh_stays_refused(self):
        """
        @tc TC-SEC01-015-S01
        @story US-SEC01-015
        @ac AC-SEC01-015-01
        In plain words: after 8 hours the refresh value is refused too, so the user has to sign in again.
        """
        service, _, clock = _build()
        made = _run(service.create(USER))
        clock.advance(hours=8, seconds=1)
        _refused(service.validate(made["access"]))
        _refused(service.rotate(made["refresh"]))

    def test_refresh_rotates_and_signout_ends_session(self):
        """
        @tc TC-SEC01-015-S01
        @story US-SEC01-015
        @ac AC-SEC01-015-01
        In plain words: each refresh gives new values and kills the old access value; the used refresh value cannot be used again; sign-out ends the session on the server.
        """
        service, repo, clock = _build()
        first = _run(service.create(USER))
        clock.advance(minutes=10)
        second = _run(service.rotate(first["refresh"]))
        assert second["access"] != first["access"] and second["refresh"] != first["refresh"]
        assert second["session_id"] == first["session_id"]
        _refused(service.validate(first["access"]))  # the old access value no longer works
        assert _run(service.validate(second["access"])).user_id == USER
        _refused(service.rotate(first["refresh"]))  # a refresh value is replaced, so the old one is a replay
        _refused(service.validate(second["access"]))  # and the replay ended the whole session
        assert repo.rows[first["session_id"]].revoked_at is not None

        third = _run(service.create(USER))
        _run(service.revoke(third["session_id"]))
        _refused(service.validate(third["access"]))
        _refused(service.rotate(third["refresh"]))

    def test_only_the_hashes_of_the_new_values_are_kept_after_a_refresh(self):
        """
        @tc TC-SEC01-015-S01
        @story US-SEC01-015
        @ac AC-SEC01-015-01
        """
        service, repo, _clock = _build()
        first = _run(service.create(USER))
        second = _run(service.rotate(first["refresh"]))
        row = repo.rows[first["session_id"]]
        assert row.access_hash == hashlib.sha256(second["access"].encode()).hexdigest()
        assert row.refresh_hash == hashlib.sha256(second["refresh"].encode()).hexdigest()
        assert row.previous_refresh_hash == hashlib.sha256(first["refresh"].encode()).hexdigest()
        assert all(v not in (first["access"], first["refresh"], second["access"], second["refresh"]) for v in vars(row).values())

    @pytest.mark.parametrize("bad", [None, "", " ", "x" * 5000, 12345, b"bytes", ["a"], "' OR 1=1 --"])
    def test_a_value_that_was_never_issued_is_refused_the_same_way(self, bad):
        """
        @tc TC-SEC01-015-S01
        @story US-SEC01-015
        @ac AC-SEC01-015-01
        """
        service, _, _ = _build()
        _refused(service.validate(bad))
        _refused(service.rotate(bad))

    def test_new_session_value_at_sign_in(self):
        """
        @tc TC-SEC01-015-S02
        @story US-SEC01-015
        @ac AC-SEC01-015-02
        In plain words: every sign-in gets values that no earlier session had, and an ended session's values stay dead.
        """
        service, _repo, _ = _build()
        seen: set[str] = set()
        for _round in range(25):
            made = _run(service.create(USER))
            assert not {made["access"], made["refresh"]} & seen
            seen |= {made["access"], made["refresh"]}
        old = _run(service.create(USER))
        _run(service.revoke(old["session_id"]))
        again = _run(service.create(USER))
        assert again["session_id"] != old["session_id"] and again["access"] != old["access"]
        _refused(service.validate(old["access"]))
        assert _run(service.validate(again["access"])).user_id == USER

    def test_the_full_sign_in_replaces_the_value_the_browser_sent(self):
        """
        @tc TC-SEC01-015-S02
        @story US-SEC01-015
        @ac AC-SEC01-015-02
        In plain words: the real sign-in flow ends a session value sent along with the sign-in and issues a new one.
        """
        from tests.security.helpers.sign_in_kit import NAME, RIGHT_WORDS, add_user, build, run

        kit = build()
        user = add_user(kit)
        first = run(kit.service.sign_in(NAME, RIGHT_WORDS, "203.0.113.9"))["session"]
        second = run(kit.service.sign_in(NAME, RIGHT_WORDS, "203.0.113.9"))["session"]
        assert {first["access"], first["refresh"]}.isdisjoint({second["access"], second["refresh"]}) and first["session_id"] != second["session_id"]
        assert run(kit.session_service.validate(second["access"])).user_id == user.id
        for row in kit.sessions.rows.values():
            assert row.access_hash != first["access"] and first["access"] not in repr(vars(row))
