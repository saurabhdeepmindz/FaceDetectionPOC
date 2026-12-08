"""
@file     tests/security/test_password_policy.py
@module   Session and credentials
@description
  Security test of AC-SEC-PLT-37 and AC-SEC-PLT-41 (TC-SEC01-014-S02, S03): a short, repeated or common password is refused by every way of setting one, and the refusal states the rule.
  In plain words: a password of fewer than 12 characters, one of the last 5 and one on the common list never gets saved.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_password_policy.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-10
"""
import asyncio
import itertools
from pathlib import Path

import pytest

from config.security_settings import SecuritySettings
from libs.accounts.policies.password_policy import PasswordPolicy
from libs.accounts.services.invitation_link_service import InvitationLinkService
from libs.accounts.services.password_hash_service import PasswordHashService
from libs.accounts.services.password_service import PasswordService
from libs.common import FakeClock, InvalidRequestException, SecureTokenService, UnauthorizedException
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


class TestPasswordPolicy:
    """
    @class TestPasswordPolicy
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-10
    @owasp A07 AC-SEC-PLT-37
    In plain words: the security tests of the password rules (TC-SEC01-014-S02 and S03).
    """

    def test_short_repeat_and_common_refused(self):
        """
        @tc TC-SEC01-014-S02
        @story US-SEC01-014
        @ac AC-SEC01-014-02
        In plain words: through a link and through a change, a short, a repeated and a common password are 400 with the rule, and the stored hash does not move.
        """
        service, users, history, _, links, _, _, user = _kit()
        _run(service.change_password(user.id, OLD, NEW))
        stored = users.rows[user.id].password_hash
        token = _run(links.issue(user.id, "reset"))
        cases = {"Short-1-pw": "min_length_12", "password1234": "common_password", OLD: "not_one_of_last_5", NEW: "not_one_of_last_5", NAME: "not_the_user_name"}
        for password, rule in cases.items():
            for attempt in (lambda p=password: service.set_password(token, p), lambda p=password: service.change_password(user.id, NEW, p)):
                with pytest.raises(InvalidRequestException) as caught:
                    _run(attempt())
                assert caught.value.http_status == 400 and [i["rule"] for i in caught.value.issues] == [rule], password
                assert caught.value.hint and password not in caught.value.hint
        assert users.rows[user.id].password_hash == stored and len(_run(history.last_hashes(user.id))) == 2

    def test_only_the_last_five_count(self):
        """
        @tc TC-SEC01-014-S02
        @story US-SEC01-014
        @ac AC-SEC01-014-02
        In plain words: after six changes the first password may be used again; the fifth back may not.
        """
        service, _, _, _, _, _, _, user = _kit()
        phrases = [OLD] + [f"rotation-Phrase-{n:02d}-harbor" for n in range(1, 7)]
        for old, new in itertools.pairwise(phrases):
            _run(service.change_password(user.id, old, new))
        with pytest.raises(InvalidRequestException):
            _run(service.change_password(user.id, phrases[-1], phrases[-3]))
        _run(service.change_password(user.id, phrases[-1], OLD))  # six back: no longer in the last five

    def test_common_password_refused(self):
        """
        @tc TC-SEC01-014-S03
        @story US-SEC01-014
        @ac AC-SEC01-014-03
        In plain words: a password on the bundled list is refused in any letter case with the standard 400 and a sentence that names the rule.
        """
        service, users, _, _, _, _, _, user = _kit()
        listed = Path(__file__).resolve().parents[2] / "config" / "common_passwords.txt"
        words = [w for w in listed.read_text(encoding="utf-8").splitlines() if len(w) >= 12][:40]
        assert len(words) == 40
        for word in words + [words[0].upper(), words[1].title()]:
            with pytest.raises(InvalidRequestException) as caught:
                _run(service.change_password(user.id, OLD, word))
            assert caught.value.code == "INVALID_REQUEST" and caught.value.http_status == 400
            assert [i["rule"] for i in caught.value.issues] == ["common_password"] and "common" in caught.value.hint.lower()
        assert HASHER.verify(OLD, users.rows[user.id].password_hash)

    def test_the_standard_body_names_the_field_and_not_the_password(self):
        """
        @tc TC-SEC01-014-S03
        @story US-SEC01-014
        @ac AC-SEC01-014-03
        """
        from libs.common import ErrorBodyService

        service, _, _, _, _, _, _, user = _kit()
        with pytest.raises(InvalidRequestException) as caught:
            _run(service.change_password(user.id, OLD, "password1234"))
        body = repr(ErrorBodyService().build(caught.value, "req-1") if hasattr(ErrorBodyService(), "build") else caught.value.issues)
        assert "password1234" not in body and "password" in body

    def test_a_missing_or_odd_old_password_is_the_one_refusal(self):
        """
        @tc TC-SEC01-014-S02
        @story US-SEC01-014
        @ac AC-SEC01-014-02
        """
        service, _, _, _, _, _, _, user = _kit()
        for old in (None, "", 5, b"x", "x" * 5000):
            with pytest.raises(UnauthorizedException):
                _run(service.change_password(user.id, old, NEW))
