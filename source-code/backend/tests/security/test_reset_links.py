"""
@file     tests/security/test_reset_links.py
@module   Session and credentials
@description
  Security test of AC-SEC-PLT-37 (TC-SEC01-014-S02): a reset or invitation link works once, expires after 7 days and a resend cancels the earlier link; the reset request gives one answer.
  In plain words: a link is single-use, short-lived and replaced by a resend; asking for a reset never says whether the account exists.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_reset_links.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-10
"""
import asyncio

import pytest

from config.security_settings import SecuritySettings
from libs.accounts.policies.password_policy import PasswordPolicy
from libs.accounts.services.invitation_link_service import InvitationLinkService
from libs.accounts.services.password_hash_service import PasswordHashService
from libs.accounts.services.password_service import ACCEPTED, PasswordService
from libs.common import FakeClock, SecureTokenService, UnauthorizedException
from tests.security.helpers.memory_account_stores import MemoryHistory, MemoryLinks, MemoryUsers

FAST = SecuritySettings(environment="test", password_hash_time_cost=1, password_hash_memory_kib=8, password_hash_parallelism=1)
HASHER = PasswordHashService(FAST)
OLD = "violet-Lantern-47-river"
NEW = "amber-Harbour-92-meadow"
NAME = "asha@example.test"


def _run(coro):
    return asyncio.run(coro)


def _kit():
    users, history, links, clock, sent = MemoryUsers(), MemoryHistory(), MemoryLinks(), FakeClock(), []
    link_service = InvitationLinkService(links, SecureTokenService(), clock)

    async def deliver(user, token):
        sent.append(token)

    service = PasswordService(users, history, link_service, PasswordPolicy(HASHER), HASHER, clock, deliver)
    return service, users, history, links, link_service, clock, sent, users.add(NAME, HASHER.hash(OLD))


class TestResetLinks:
    """
    @class TestResetLinks
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-10
    @owasp A07 AC-SEC-PLT-37
    In plain words: the security tests of the links (TC-SEC01-014-S02).
    """

    def test_link_once_7_days_resend_cancels(self):
        """
        @tc TC-SEC01-014-S02
        @story US-SEC01-014
        @ac AC-SEC01-014-02
        In plain words: a link sets one password; after 7 days it is refused; a resend kills the earlier one (fake clock).
        """
        service, users, _, _, links, clock, sent, user = _kit()
        first = _run(links.issue(user.id, "invitation"))
        _run(service.set_password(first, NEW))
        with pytest.raises(UnauthorizedException):
            _run(service.set_password(first, "second-Use-Phrase-77"))  # once
        _run(service.request_reset(NAME))
        _run(service.request_reset(NAME))  # the resend
        with pytest.raises(UnauthorizedException):
            _run(service.set_password(sent[0], "cancelled-Link-Phrase-5"))
        clock.advance(days=6, hours=23, minutes=59)
        _run(links.peek(sent[1]))  # still open just inside 7 days
        clock.advance(minutes=2)
        with pytest.raises(UnauthorizedException):
            _run(service.set_password(sent[1], "late-Link-Phrase-66"))  # after 7 days
        assert HASHER.verify(NEW, users.rows[user.id].password_hash)

    def test_the_reset_request_gives_one_answer_for_every_account(self):
        """
        @tc TC-SEC01-014-S02
        @story US-SEC01-014
        @ac AC-SEC01-014-02
        """
        service, users, _, _, _, _, sent, _ = _kit()
        users.add("locked@example.test", HASHER.hash(OLD), status="locked")
        answers = {repr(_run(service.request_reset(n))) for n in (NAME, "nobody@example.test", "locked@example.test", "", "' OR 1=1 --", "x" * 1000, None)}
        assert answers == {repr(ACCEPTED)} and len(sent) == 1

    def test_only_the_hash_of_a_link_is_stored(self):
        """
        @tc TC-SEC01-014-S02
        @story US-SEC01-014
        @ac AC-SEC01-014-02
        """
        import hashlib

        service, _, _, links, _, _, sent, _ = _kit()
        _run(service.request_reset(NAME))
        row = next(iter(links.rows.values()))
        assert row.token_hash == hashlib.sha256(sent[0].encode()).hexdigest() and sent[0] not in repr(vars(row))

    def test_a_link_of_one_user_cannot_set_the_password_of_another(self):
        """
        @tc TC-SEC01-014-S02
        @story US-SEC01-014
        @ac AC-SEC01-014-02
        """
        service, users, _, _, links, _, _, user = _kit()
        other = users.add("other@example.test", HASHER.hash("other-Phrase-12-forest"))
        token = _run(links.issue(user.id, "reset"))
        _run(service.set_password(token, NEW))
        assert HASHER.verify("other-Phrase-12-forest", users.rows[other.id].password_hash)

    def test_a_forged_or_guessed_link_is_refused(self):
        """
        @tc TC-SEC01-014-S02
        @story US-SEC01-014
        @ac AC-SEC01-014-02
        """
        service, _, _, _, _, _, _, user = _kit()
        for forged in (SecureTokenService().new_token(), "A" * 43, user.id.hex, str(user.id), "../" + "a" * 43, None):
            with pytest.raises(UnauthorizedException):
                _run(service.set_password(forged, NEW))
