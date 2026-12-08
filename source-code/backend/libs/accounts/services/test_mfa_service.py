"""
@file     libs/accounts/services/test_mfa_service.py
@module   Session and credentials
@description
  Unit tests of MfaService; TC-SEC01-016-S02 (a correct code works once; one step either side; no secret in the open).
  In plain words: an authenticator code is checked against the stored sealed seed, with one 30-second step either side, and works once.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/services/test_mfa_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-016
@subtask  ST-SEC01-016-BE-04
"""
import asyncio
import base64
import uuid

import pyotp
import pytest
from pydantic import SecretStr

from config.security_settings import SecuritySettings
from libs.accounts.services.mfa_service import STEP_SECONDS, MfaService
from libs.common import FakeClock, SecretCipherService
from tests.security.helpers.memory_mfa_repository import MemoryMfaRepository

KEY = base64.urlsafe_b64encode(bytes(range(32))).decode()
USER = uuid.UUID("99999999-9999-4999-8999-999999999999")
OTHER = uuid.UUID("aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa")


def _run(coro):
    return asyncio.run(coro)


def _build():
    clock, repo = FakeClock(), MemoryMfaRepository()
    cipher = SecretCipherService(SecuritySettings(environment="test", secret_cipher_key=SecretStr(KEY)))
    return MfaService(repo, cipher, clock), repo, clock


def _code(secret, clock, step_offset=0):
    return pyotp.TOTP(secret).at(clock.now_utc().timestamp() + step_offset * STEP_SECONDS)


def _enrolled():
    service, repo, clock = _build()
    secret = _run(service.begin_enrolment(USER, "asha@example.test"))["secret"]
    assert _run(service.confirm_enrolment(USER, _code(secret, clock)))
    clock.advance(seconds=STEP_SECONDS)  # the confirming code used its step; the next sign-in is a later step
    return service, repo, clock, secret


class TestMfaService:
    """
    @class TestMfaService
    @story US-SEC01-016
    @subtask ST-SEC01-016-BE-04
    @owasp A07 AC-SEC-PLT-42
    In plain words: the unit tests of the second-factor checks (the security-suite case is TC-SEC01-016-S02).
    """

    def test_tc_sec01_016_s02(self):
        """
        @tc TC-SEC01-016-S02
        @story US-SEC01-016
        @ac AC-SEC01-016-02
        In plain words: a right code is accepted once; the same code again, a wrong code and a missing factor are refused.
        """
        service, _, clock, secret = _enrolled()
        good = _code(secret, clock)
        assert _run(service.verify(USER, good)) is True
        assert _run(service.verify(USER, good)) is False  # a repeat inside the window
        assert _run(service.verify(USER, "000000" if good != "000000" else "111111")) is False
        assert _run(service.verify(OTHER, good)) is False  # a user with no factor

    def test_enrolment_returns_the_seed_once_and_stores_it_sealed(self):
        """
        @tc -
        @story US-SEC01-016
        """
        service, repo, _ = _build()
        made = _run(service.begin_enrolment(USER, "asha@example.test"))
        assert len(made["secret"]) >= 16 and made["uri"].startswith("otpauth://totp/")
        assert "FaceDetectAPI" in made["uri"] and made["secret"] in made["uri"]
        stored = repo.rows[USER]
        assert made["secret"] not in stored.secret_encrypted and stored.secret_encrypted.startswith("v1.")
        assert stored.confirmed_at is None

    def test_an_unconfirmed_factor_does_not_pass_a_sign_in(self):
        """
        @tc -
        @story US-SEC01-016
        In plain words: the factor counts only after the first correct code confirmed it.
        """
        service, _, clock = _build()
        secret = _run(service.begin_enrolment(USER, "a@example.test"))["secret"]
        assert _run(service.verify(USER, _code(secret, clock))) is False

    def test_confirm_needs_a_right_code_and_works_once(self):
        """
        @tc -
        @story US-SEC01-016
        """
        service, repo, clock = _build()
        secret = _run(service.begin_enrolment(USER, "a@example.test"))["secret"]
        assert _run(service.confirm_enrolment(USER, "123456" if _code(secret, clock) != "123456" else "654321")) is False
        assert repo.rows[USER].confirmed_at is None
        assert _run(service.confirm_enrolment(USER, _code(secret, clock))) is True
        assert _run(service.confirm_enrolment(USER, _code(secret, clock))) is False
        assert _run(service.confirm_enrolment(OTHER, "123456")) is False

    def test_one_step_either_side_is_accepted_and_two_are_not(self):
        """
        @tc -
        @story US-SEC01-016
        In plain words: a slow clock or a slow typist is allowed one 30-second step; two steps off is refused.
        """
        service, _, clock, secret = _enrolled()
        assert _run(service.verify(USER, _code(secret, clock, +1))) is True
        service, _, clock, secret = _enrolled()
        clock.advance(seconds=STEP_SECONDS)  # the step before now is then newer than the confirming one
        assert _run(service.verify(USER, _code(secret, clock, -1))) is True
        service, _, clock, secret = _enrolled()
        assert _run(service.verify(USER, _code(secret, clock, +2))) is False
        service, _, clock, secret = _enrolled()
        assert _run(service.verify(USER, _code(secret, clock, -2))) is False

    def test_an_older_step_after_a_newer_one_was_used_is_refused(self):
        """
        @tc -
        @story US-SEC01-016
        In plain words: using the newest allowed code blocks the earlier ones, so no code can be replayed.
        """
        service, _, clock, secret = _enrolled()
        assert _run(service.verify(USER, _code(secret, clock, +1))) is True
        assert _run(service.verify(USER, _code(secret, clock, 0))) is False
        assert _run(service.verify(USER, _code(secret, clock, -1))) is False

    def test_the_next_step_works_again(self):
        """
        @tc -
        @story US-SEC01-016
        """
        service, _, clock, secret = _enrolled()
        assert _run(service.verify(USER, _code(secret, clock))) is True
        clock.advance(seconds=STEP_SECONDS)
        assert _run(service.verify(USER, _code(secret, clock))) is True

    @pytest.mark.parametrize("bad", [None, "", " ", "12345", "1234567", "abcdef", "12 456", 123456, b"123456", ["123456"], "123456\n", "１２３４５６"])
    def test_a_value_that_is_not_six_digits_is_refused_without_a_crash(self, bad):
        """
        @tc -
        @story US-SEC01-016
        """
        service, _, _, _ = _enrolled()
        assert _run(service.verify(USER, bad)) is False

    def test_enrolling_again_replaces_the_seed_and_needs_a_new_confirmation(self):
        """
        @tc -
        @story US-SEC01-016
        """
        service, repo, clock, old = _enrolled()
        new = _run(service.begin_enrolment(USER, "a@example.test"))["secret"]
        assert new != old and repo.rows[USER].confirmed_at is None
        clock.advance(seconds=STEP_SECONDS)
        assert _run(service.verify(USER, _code(old, clock))) is False

    def test_a_seed_sealed_for_one_user_does_not_open_for_another(self):
        """
        @tc -
        @story US-SEC01-016
        In plain words: the user id is part of the seal, so a copied row cannot be used for a different account.
        """
        service, repo, clock, secret = _enrolled()
        repo.rows[OTHER] = repo.rows[USER].__class__(id=uuid.uuid4(), user_id=OTHER, secret_encrypted=repo.rows[USER].secret_encrypted,
                                                      confirmed_at=clock.now_utc())
        assert _run(service.verify(OTHER, _code(secret, clock))) is False

    def test_a_damaged_stored_seed_is_a_refusal_not_a_crash(self):
        """
        @tc -
        @story US-SEC01-016
        """
        service, repo, clock, secret = _enrolled()
        repo.rows[USER].secret_encrypted = "v1.damaged"
        assert _run(service.verify(USER, _code(secret, clock))) is False
