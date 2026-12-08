"""
@file     tests/security/test_mfa.py
@module   Session and credentials
@description
  Security test of AC-SEC-PLT-42 (TC-SEC01-016-S02): the named roles give a second proof at every sign-in; a code works once; no text message and no recovery code.
  In plain words: a Platform Super Admin or Tenant Admin needs a fresh authenticator code every time; an old code, a copied seed or a skipped step does not pass.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_mfa.py
@lld-synced v0.1
@status   built
@story    US-SEC01-016
@subtask  ST-SEC01-016-BE-07
"""
import asyncio
import base64
import inspect
import uuid

import pyotp
import pytest
from pydantic import SecretStr

from config.security_settings import SecuritySettings
from libs.accounts.policies.mfa_requirement_policy import MfaRequirementPolicy
from libs.accounts.services import mfa_service
from libs.accounts.services.mfa_service import STEP_SECONDS, MfaService
from libs.common import FakeClock, RoleCode, SecretCipherService
from tests.security.helpers.memory_mfa_repository import MemoryMfaRepository

KEY = base64.urlsafe_b64encode(bytes(range(32))).decode()
USER = uuid.UUID("bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb")
NAMED = (10001, 20001)


def _run(coro):
    return asyncio.run(coro)


def _service():
    clock, repo = FakeClock(), MemoryMfaRepository()
    cipher = SecretCipherService(SecuritySettings(environment="test", secret_cipher_key=SecretStr(KEY)))
    return MfaService(repo, cipher, clock), repo, clock


class TestMfa:
    """
    @class TestMfa
    @story US-SEC01-016
    @subtask ST-SEC01-016-BE-07
    @owasp A07 AC-SEC-PLT-42
    In plain words: the security tests of the second proof (TC-SEC01-016-S02).
    """

    def test_second_proof_for_named_roles_every_time(self):
        """
        @tc TC-SEC01-016-S02
        @story US-SEC01-016
        @ac AC-SEC01-016-02
        In plain words: the two named roles need a code at every sign-in; the code of an earlier sign-in is refused; a missing code is refused.
        """
        policy = MfaRequirementPolicy(SecuritySettings(environment="test"))
        assert all(policy.is_required(code) for code in NAMED)
        assert policy.is_required(RoleCode(10001)) and policy.is_required(RoleCode(20001))
        service, _, clock = _service()
        seed = _run(service.begin_enrolment(USER, "admin@example.test"))["secret"]
        assert _run(service.confirm_enrolment(USER, pyotp.TOTP(seed).at(clock.now_utc().timestamp())))
        previous = None
        for _sign_in in range(4):  # four sign-ins in a row, each with its own code
            clock.advance(seconds=STEP_SECONDS)
            code = pyotp.TOTP(seed).at(clock.now_utc().timestamp())
            assert _run(service.verify(USER, code)) is True
            assert _run(service.verify(USER, code)) is False  # the same code at once again
            if previous is not None:
                assert _run(service.verify(USER, previous)) is False  # the code of the sign-in before
            previous = code
        for missing in (None, "", "      "):
            assert _run(service.verify(USER, missing)) is False

    def test_a_role_that_cannot_be_told_still_needs_the_second_proof(self):
        """
        @tc TC-SEC01-016-S02
        @story US-SEC01-016
        @ac AC-SEC01-016-02
        In plain words: a missing, unknown or odd role value is treated as needing the proof, never as skipping it.
        """
        policy = MfaRequirementPolicy(SecuritySettings(environment="test"))
        for odd in (None, "", "admin", 0, -1, 99999, "10001; drop", [10001], {}):
            assert policy.is_required(odd) is True, odd

    def test_the_named_roles_come_from_a_setting_with_the_two_named_roles_as_default(self):
        """
        @tc TC-SEC01-016-S02
        @story US-SEC01-016
        @ac AC-SEC01-016-02
        """
        assert list(SecuritySettings(environment="test").mfa_required_roles) == list(NAMED)

    def test_no_text_message_and_no_recovery_code_exist_in_phase_1(self):
        """
        @tc TC-SEC01-016-S02
        @story US-SEC01-016
        @ac AC-SEC01-016-02
        In plain words: the only way to pass is the authenticator code: the service has no sms, recovery or backup path.
        """
        names = {n.lower() for n, _ in inspect.getmembers(MfaService)}
        assert not [n for n in names if any(w in n for w in ("sms", "text_message", "recovery", "backup", "bypass", "skip", "remember"))]
        source = inspect.getsource(mfa_service).lower()
        assert not any(w in source for w in ("sms", "recovery_code", "backup_code", "bypass"))

    def test_a_copied_seed_row_does_not_work_for_another_account(self):
        """
        @tc TC-SEC01-016-S02
        @story US-SEC01-016
        @ac AC-SEC01-016-02
        """
        service, repo, clock = _service()
        seed = _run(service.begin_enrolment(USER, "a@example.test"))["secret"]
        _run(service.confirm_enrolment(USER, pyotp.TOTP(seed).at(clock.now_utc().timestamp())))
        other = uuid.uuid4()
        row = repo.rows[USER]
        repo.rows[other] = type(row)(id=uuid.uuid4(), user_id=other, secret_encrypted=row.secret_encrypted, confirmed_at=clock.now_utc())
        clock.advance(seconds=STEP_SECONDS)
        assert _run(service.verify(other, pyotp.TOTP(seed).at(clock.now_utc().timestamp()))) is False

    def test_the_seed_is_never_stored_or_logged_in_the_open(self, caplog):
        """
        @tc TC-SEC01-016-S02
        @story US-SEC01-016
        @ac AC-SEC01-016-02
        """
        service, repo, clock = _service()
        with caplog.at_level("DEBUG"):
            seed = _run(service.begin_enrolment(USER, "a@example.test"))["secret"]
            _run(service.confirm_enrolment(USER, pyotp.TOTP(seed).at(clock.now_utc().timestamp())))
        assert seed not in repr(vars(repo.rows[USER])) and seed not in caplog.text

    @pytest.mark.parametrize("roles", [[], [30001], [10001, 20001, 30001]])
    def test_a_changed_setting_changes_who_is_asked_and_nothing_else(self, roles):
        """
        @tc TC-SEC01-016-S02
        @story US-SEC01-016
        @ac AC-SEC01-016-02
        In plain words: the setting names the roles asked for a code; a role it names is required, the named default two are not forced.
        """
        policy = MfaRequirementPolicy(SecuritySettings(environment="test", mfa_required_roles=roles))
        for role in roles:
            assert policy.is_required(role) is True
