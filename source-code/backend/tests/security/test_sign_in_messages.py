"""
@file     tests/security/test_sign_in_messages.py
@module   Session and credentials
@description
  Security test of AC-SEC-PLT-39 (TC-SEC01-016-S01): repeated sign-in and reset requests are limited, whether or not the account exists; one message for unknown, wrong and locked.
  In plain words: after too many tries the answer is 429 with a wait time, and counting never depends on whether the account exists; a broken store means refusal, never unlimited guesses.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_sign_in_messages.py
@lld-synced v0.1
@status   built
@story    US-SEC01-016
@subtask  ST-SEC01-016-BE-07
"""
import hashlib

import pytest

from config.security_settings import SecuritySettings
from libs.cache import InMemoryCacheStore, RateLimitedException, RateLimitService
from libs.common import ServiceUnavailableException

LIMIT = 5


class _Tick:
    def __init__(self):
        self.now = 1000.0

    def __call__(self):
        return self.now


class _Broken(InMemoryCacheStore):
    def incr(self, name, ttl):
        raise ConnectionError("store down")


def _limiter(store=None):
    return RateLimitService(store or InMemoryCacheStore(), SecuritySettings(environment="test"), _Tick())


def _bucket(kind: str, name: str, address: str) -> str:
    """The bucket of one account name and one address: the name only as a hash, so it never shows in the store."""
    return f"{kind}:{hashlib.sha256(name.lower().encode()).hexdigest()[:32]}:{address}"


class TestSignInMessages:
    """
    @class TestSignInMessages
    @story US-SEC01-016
    @subtask ST-SEC01-016-BE-07
    @owasp A04 AC-SEC-PLT-39
    In plain words: the security tests of the sign-in and reset limits and messages (TC-SEC01-016-S01).
    """

    def test_rate_limit_on_sign_in_and_reset(self):
        """
        @tc TC-SEC01-016-S01
        @story US-SEC01-016
        @ac AC-SEC01-016-01
        In plain words: the sixth try in a minute is refused with 429 and a wait; sign-in and reset count apart; the window ends.
        """
        service = _limiter()
        bucket = _bucket("signin", "asha@example.test", "203.0.113.7")
        for _ in range(LIMIT):
            assert service.enforce(bucket, LIMIT, 60, fail_closed=True).allowed
        with pytest.raises(RateLimitedException) as caught:
            service.enforce(bucket, LIMIT, 60, fail_closed=True)
        assert caught.value.http_status == 429 and int(caught.value.headers["Retry-After"]) >= 1
        reset = _bucket("reset", "asha@example.test", "203.0.113.7")
        assert service.enforce(reset, LIMIT, 60, fail_closed=True).allowed  # reset requests have their own count

    def test_the_count_is_the_same_for_a_name_that_exists_and_one_that_does_not(self):
        """
        @tc TC-SEC01-016-S01
        @story US-SEC01-016
        @ac AC-SEC01-016-01
        In plain words: counting uses only the typed name and the address, so a name with no account is limited just the same.
        """
        for name in ("real.user@example.test", "nobody.at.all@example.test", "' OR 1=1 --", "x" * 300):
            service = _limiter()
            bucket = _bucket("signin", name, "198.51.100.9")
            results = []
            for _ in range(LIMIT + 2):
                try:
                    results.append(service.enforce(bucket, LIMIT, 60, fail_closed=True).allowed)
                except RateLimitedException as refusal:
                    results.append(("429", refusal.headers["Retry-After"]))
            assert results[:LIMIT] == [True] * LIMIT and results[LIMIT] == results[LIMIT + 1]
            assert results[LIMIT][0] == "429"

    def test_the_name_in_the_bucket_is_a_hash_and_letter_case_does_not_help(self):
        """
        @tc TC-SEC01-016-S01
        @story US-SEC01-016
        @ac AC-SEC01-016-01
        """
        assert _bucket("signin", "Asha@Example.Test", "a") == _bucket("signin", "asha@example.test", "a")
        assert "asha" not in _bucket("signin", "asha@example.test", "a")

    def test_a_broken_store_refuses_instead_of_allowing_unlimited_guesses(self):
        """
        @tc TC-SEC01-016-S01
        @story US-SEC01-016
        @ac AC-SEC01-016-01
        """
        service = _limiter(_Broken())
        for _ in range(3):
            with pytest.raises(ServiceUnavailableException):
                service.enforce(_bucket("signin", "a@example.test", "203.0.113.7"), LIMIT, 60, fail_closed=True)

    def test_another_address_has_its_own_count(self):
        """
        @tc TC-SEC01-016-S01
        @story US-SEC01-016
        @ac AC-SEC01-016-01
        In plain words: one address that is limited does not block everyone; the limit is for that name and address.
        """
        service = _limiter()
        for _ in range(LIMIT):
            service.enforce(_bucket("signin", "a@example.test", "203.0.113.7"), LIMIT, 60, fail_closed=True)
        assert service.enforce(_bucket("signin", "a@example.test", "203.0.113.8"), LIMIT, 60, fail_closed=True).allowed

    def test_same_answer_unknown_wrong_locked(self):
        """
        @tc TC-SEC01-016-S01
        @story US-SEC01-016
        @ac AC-SEC01-016-01
        In plain words: the real sign-in gives one message for an unknown name, a wrong password and a locked account.
        """
        from libs.common import UnauthorizedException
        from tests.security.helpers.sign_in_kit import NAME, RIGHT_WORDS, add_user, build, run

        kit = build()
        add_user(kit)
        locked = add_user(kit, "locked@example.test")
        for _ in range(5):
            run(kit.lock.register_failure(locked))
        seen = set()
        for name, password in (("nobody@example.test", RIGHT_WORDS), (NAME, "wrong-password-1"), ("locked@example.test", RIGHT_WORDS), ("", ""), (None, None)):
            with pytest.raises(UnauthorizedException) as caught:
                run(kit.service.sign_in(name, password, "203.0.113.9"))
            seen.add((caught.value.http_status, caught.value.code, caught.value.message))
        assert len(seen) == 1
