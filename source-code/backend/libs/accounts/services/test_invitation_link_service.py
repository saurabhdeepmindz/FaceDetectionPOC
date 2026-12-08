"""
@file     libs/accounts/services/test_invitation_link_service.py
@module   Session and credentials
@description
  Unit tests of InvitationLinkService; TC-SEC01-014-S02 (link works once, 7 days, a resend cancels the earlier link).
  In plain words: a reset or invitation link works once, expires after 7 days, and a new link cancels the earlier one.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/services/test_invitation_link_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-07
"""
import asyncio
import hashlib
import uuid

import pytest

from libs.accounts.models.invitation_link_model import InvitationLinkModel
from libs.accounts.repositories.invitation_link.contract import InvitationLinkRepository
from libs.accounts.services.invitation_link_service import LINK_DAYS, InvitationLinkService
from libs.common import FakeClock, SecureTokenService, UnauthorizedException

USER = uuid.UUID("44444444-4444-4444-8444-444444444444")
OTHER = uuid.UUID("55555555-5555-4555-8555-555555555555")


class MemoryLinks(InvitationLinkRepository):
    def __init__(self):
        self.rows = {}

    async def add(self, link):
        link.id = link.id or uuid.uuid4()
        self.rows[link.id] = link
        return link

    async def get_by_hash(self, token_hash):
        return next((r for r in self.rows.values() if r.token_hash == token_hash), None)

    async def cancel_open(self, user_id, now):
        n = 0
        for r in self.rows.values():
            if r.user_id == user_id and r.used_at is None and r.cancelled_at is None:
                r.cancelled_at, n = now, n + 1
        return n

    async def mark_used(self, link_id, now):
        r = self.rows.get(link_id)
        if r is None or r.used_at or r.cancelled_at or r.expires_at <= now:
            return False
        r.used_at = now
        return True


def _build():
    clock, repo = FakeClock(), MemoryLinks()
    return InvitationLinkService(repo, SecureTokenService(), clock), repo, clock


def _run(coro):
    return asyncio.run(coro)


def _refused(service, raw):
    with pytest.raises(UnauthorizedException) as caught:
        _run(service.consume(raw))
    return caught.value


class TestInvitationLinkService:
    """
    @class TestInvitationLinkService
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-07
    @owasp A07 AC-SEC-PLT-37
    In plain words: the unit tests of the link rules (the security-suite case is TC-SEC01-014-S02).
    """

    def test_tc_sec01_014_s02(self):
        """
        @tc TC-SEC01-014-S02
        @story US-SEC01-014
        @ac AC-SEC01-014-02
        In plain words: works once; refused after 7 days; a resend cancels the earlier link.
        """
        service, _repo, clock = _build()
        first = _run(service.issue(USER, "reset"))
        assert LINK_DAYS == 7
        link = _run(service.consume(first))
        assert (link.user_id, link.purpose) == (USER, "reset")
        _refused(service, first)  # works once
        old = _run(service.issue(USER, "invitation"))
        new = _run(service.issue(USER, "invitation"))  # the resend
        _refused(service, old)
        assert _run(service.consume(new)).purpose == "invitation"
        late = _run(service.issue(USER, "reset"))
        clock.advance(days=7, seconds=1)
        _refused(service, late)  # after 7 days
        fresh = _run(service.issue(USER, "reset"))
        clock.advance(days=6, hours=23)
        assert _run(service.consume(fresh)).user_id == USER  # still inside 7 days

    def test_only_the_hash_is_stored_and_the_token_is_long(self):
        """
        @tc -
        @story US-SEC01-014
        """
        service, repo, _ = _build()
        raw = _run(service.issue(USER, "reset"))
        (row,) = repo.rows.values()
        assert row.token_hash == hashlib.sha256(raw.encode()).hexdigest()
        assert raw not in repr(vars(row)) and len(raw) >= 43

    def test_a_resend_cancels_only_that_users_open_links(self):
        """
        @tc -
        @story US-SEC01-014
        """
        service, _repo, _ = _build()
        mine, theirs = _run(service.issue(USER, "reset")), _run(service.issue(OTHER, "reset"))
        _run(service.issue(USER, "reset"))
        _refused(service, mine)
        assert _run(service.consume(theirs)).user_id == OTHER

    def test_expiry_is_exactly_seven_days_ahead(self):
        """
        @tc -
        @story US-SEC01-014
        """
        service, repo, clock = _build()
        _run(service.issue(USER, "reset"))
        (row,) = repo.rows.values()
        assert row.expires_at == clock.add_days(clock.now_utc(), 7)

    @pytest.mark.parametrize("bad", [None, "", " ", "short", "x" * 500, 12345, b"bytes-token-bytes-token-bytes-token", ["a" * 43], "../" + "a" * 43])
    def test_a_value_that_is_not_a_link_token_gets_the_one_refusal(self, bad):
        """
        @tc -
        @story US-SEC01-014
        """
        service, _, _ = _build()
        assert _refused(service, bad).hint == _refused(service, "z" * 43).hint

    def test_unknown_used_cancelled_and_expired_get_the_same_refusal(self):
        """
        @tc -
        @story US-SEC01-014
        In plain words: the answer does not say which reason applied.
        """
        service, _repo, clock = _build()
        used = _run(service.issue(USER, "reset"))
        _run(service.consume(used))
        cancelled = _run(service.issue(OTHER, "reset"))
        _run(service.issue(OTHER, "reset"))
        expired = _run(service.issue(uuid.uuid4(), "reset"))
        clock.advance(days=8)
        errors = [_refused(service, raw) for raw in (used, cancelled, expired, "u" * 43)]
        assert {(e.code, e.http_status, e.hint) for e in errors} == {(errors[0].code, errors[0].http_status, errors[0].hint)}

    def test_two_uses_at_the_same_moment_only_one_wins(self):
        """
        @tc -
        @story US-SEC01-014
        In plain words: the check and the mark happen in one step, so a second use of the same link is refused.
        """
        service, _repo, _ = _build()
        raw = _run(service.issue(USER, "reset"))

        async def both():
            return await asyncio.gather(service.consume(raw), service.consume(raw), return_exceptions=True)

        results = _run(both())
        assert sum(isinstance(r, InvitationLinkModel) for r in results) == 1
        assert sum(isinstance(r, UnauthorizedException) for r in results) == 1

    @pytest.mark.parametrize("purpose", ["", "admin", None, "RESET", 5])
    def test_an_unknown_purpose_is_not_issued(self, purpose):
        """
        @tc -
        @story US-SEC01-014
        """
        service, repo, _ = _build()
        with pytest.raises(ValueError):
            _run(service.issue(USER, purpose))
        assert not repo.rows


class TestCancelOpen:
    def test_cancel_open_closes_the_open_links_only_of_that_user(self):
        """@tc TC-PLT01-003-P01"""
        repo = MemoryLinks()
        svc = InvitationLinkService(repo, SecureTokenService(), FakeClock())
        asyncio.run(svc.issue(USER, "invitation"))
        asyncio.run(svc.issue(OTHER, "invitation"))
        assert asyncio.run(svc.cancel_open(USER)) == 1
        assert asyncio.run(svc.cancel_open(USER)) == 0
        assert sum(1 for r in repo.rows.values() if r.user_id == OTHER and r.cancelled_at is None) == 1


class TestLinkPurposes:
    """
    @class TestLinkPurposes
    @story US-LGN01-007
    @subtask ST-LGN01-007-BE-08
    In plain words: all four purposes can be issued and read; another purpose is refused.
    """

    @pytest.mark.parametrize("purpose", ["invitation", "reset", "mfa_reset", "both"])
    def test_every_purpose_is_issued_and_peeked(self, purpose):
        """@tc TC-LGN01-007-J01"""
        service, repo, _ = _build()
        raw = _run(service.issue(USER, purpose))
        assert _run(service.peek(raw)).purpose == purpose

    @pytest.mark.parametrize("purpose", ["admin", "", "INVITATION", None])
    def test_another_purpose_is_refused(self, purpose):
        """@tc TC-LGN01-007-P01"""
        service, _, _ = _build()
        with pytest.raises(ValueError):
            _run(service.issue(USER, purpose))

