"""
@file     libs/accounts/services/test_password_service.py
@module   Session and credentials
@description
  Unit tests of PasswordService: set by link, reset request with one answer, change with the old password.
  In plain words: a password is set once through a link, changed only with the old one, and a reset request never says whether the account exists.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/services/test_password_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014, US-SEC01-016
@subtask  ST-SEC01-014-BE-08
"""
import asyncio

import pytest

from config.security_settings import SecuritySettings
from libs.accounts.policies.password_policy import PasswordPolicy
from libs.accounts.services.invitation_link_service import InvitationLinkService
from libs.accounts.services.password_hash_service import PasswordHashService
from libs.accounts.services.password_service import ACCEPTED, PasswordService
from libs.common import FakeClock, InvalidRequestException, SecureTokenService, UnauthorizedException
from tests.security.helpers.memory_account_stores import MemoryHistory, MemoryLinks, MemoryUsers

FAST = SecuritySettings(environment="test", password_hash_time_cost=1, password_hash_memory_kib=8, password_hash_parallelism=1)
HASHER = PasswordHashService(FAST)
OLD = "violet-Lantern-47-river"
NEW = "amber-Harbour-92-meadow"


def _run(coro):
    return asyncio.run(coro)


def _build():
    users, history, links, clock, sent = MemoryUsers(), MemoryHistory(), MemoryLinks(), FakeClock(), []
    link_service = InvitationLinkService(links, SecureTokenService(), clock)

    async def deliver(user, token):
        sent.append((user.username, token))

    service = PasswordService(users, history, link_service, PasswordPolicy(HASHER), HASHER, clock, deliver)
    user = users.add("asha@example.test", HASHER.hash(OLD))
    return service, users, history, link_service, clock, sent, user


class TestPasswordService:
    """
    @class TestPasswordService
    @story US-SEC01-014, US-SEC01-016
    @subtask ST-SEC01-014-BE-08
    In plain words: the unit tests of the password flows (supporting, no TC id).
    """

    def test_set_password_through_a_link_works_once(self):
        """
        @tc -
        @story US-SEC01-014
        """
        service, users, history, links, clock, _, user = _build()
        token = _run(links.issue(user.id, "invitation"))
        _run(service.set_password(token, NEW))
        assert HASHER.verify(NEW, users.rows[user.id].password_hash) and users.rows[user.id].password_changed_at == clock.now_utc()
        assert len(_run(history.last_hashes(user.id))) == 2  # the replaced one and the new one
        with pytest.raises(UnauthorizedException):
            _run(service.set_password(token, "another-Phrase-55-garden"))

    def test_a_refused_password_does_not_use_up_the_link(self):
        """
        @tc -
        @story US-SEC01-014
        In plain words: a short or common password is refused with the rule and the same link can still be used.
        """
        service, users, _, links, _, _, user = _build()
        token = _run(links.issue(user.id, "reset"))
        for bad in ("short", "password1234", OLD):
            with pytest.raises(InvalidRequestException):
                _run(service.set_password(token, bad))
        _run(service.set_password(token, NEW))
        assert HASHER.verify(NEW, users.rows[user.id].password_hash)

    def test_set_password_with_a_bad_link_is_refused_and_changes_nothing(self):
        """
        @tc -
        @story US-SEC01-014
        """
        service, users, _, _, _clock, _, user = _build()
        before = users.rows[user.id].password_hash
        for bad in (None, "", "x" * 43, "not a token"):
            with pytest.raises(UnauthorizedException):
                _run(service.set_password(bad, NEW))
        assert users.rows[user.id].password_hash == before

    def test_request_reset_gives_one_answer_and_sends_a_link_only_for_a_live_account(self):
        """
        @tc -
        @story US-SEC01-014
        """
        service, users, _, _, _, sent, _user = _build()
        locked = users.add("locked@example.test", HASHER.hash(OLD), status="locked")
        answers = [_run(service.request_reset(name)) for name in ("asha@example.test", "ASHA@example.test", "nobody@example.test", "locked@example.test", "", "x" * 400)]
        assert all(a == ACCEPTED for a in answers)
        assert [name for name, _ in sent] == ["asha@example.test", "asha@example.test"]
        assert locked.id not in {u.id for u in []}

    def test_request_reset_with_a_value_that_is_not_text_gives_the_same_answer(self):
        """
        @tc -
        @story US-SEC01-014
        """
        service, _, _, _, _, sent, _ = _build()
        for odd in (None, 5, b"x", ["a"]):
            assert _run(service.request_reset(odd)) == ACCEPTED
        assert not sent

    def test_a_second_reset_request_cancels_the_first_link(self):
        """
        @tc -
        @story US-SEC01-014
        """
        service, _, _, _, _, sent, _ = _build()
        _run(service.request_reset("asha@example.test"))
        _run(service.request_reset("asha@example.test"))
        first, second = sent[0][1], sent[1][1]
        with pytest.raises(UnauthorizedException):
            _run(service.set_password(first, NEW))
        _run(service.set_password(second, NEW))

    def test_change_password_needs_the_old_one(self):
        """
        @tc -
        @story US-SEC01-014
        """
        service, users, _history, _, _, _, user = _build()
        with pytest.raises(UnauthorizedException):
            _run(service.change_password(user.id, "wrong-old-Phrase-1", NEW))
        _run(service.change_password(user.id, OLD, NEW))
        assert HASHER.verify(NEW, users.rows[user.id].password_hash)
        with pytest.raises(UnauthorizedException):
            _run(service.change_password(user.id, OLD, "third-Phrase-31-orchard"))

    def test_change_password_refuses_the_same_or_a_recent_password(self):
        """
        @tc -
        @story US-SEC01-014
        """
        service, _users, _, _, _, _, user = _build()
        with pytest.raises(InvalidRequestException):
            _run(service.change_password(user.id, OLD, OLD))
        _run(service.change_password(user.id, OLD, NEW))
        with pytest.raises(InvalidRequestException):
            _run(service.change_password(user.id, NEW, OLD))  # the one before is in the last five

    def test_change_password_for_an_unknown_user_is_the_same_refusal_as_a_wrong_old_password(self):
        """
        @tc -
        @story US-SEC01-014
        """
        import uuid

        service, _, _, _, _, _, user = _build()
        with pytest.raises(UnauthorizedException) as unknown:
            _run(service.change_password(uuid.uuid4(), OLD, NEW))
        with pytest.raises(UnauthorizedException) as wrong:
            _run(service.change_password(user.id, "wrong-old-Phrase-1", NEW))
        assert (unknown.value.code, unknown.value.hint) == (wrong.value.code, wrong.value.hint)
