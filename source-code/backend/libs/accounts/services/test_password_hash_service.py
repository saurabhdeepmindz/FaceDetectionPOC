"""
@file     libs/accounts/services/test_password_hash_service.py
@module   Session and credentials
@description
  Unit tests of the password hash service.
  In plain words: the hash is Argon2id with its own salt; a right password verifies; everything else is False.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/services/test_password_hash_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-013
@subtask  ST-SEC01-013-BE-06
@owasp   A02 AC-SEC-PLT-07
"""
import re

import pytest

from config.security_settings import SecuritySettings
from libs.accounts.services.password_hash_service import MAX_PASSWORD_CHARS, PasswordHashService

FAST = SecuritySettings(environment="test", password_hash_time_cost=1, password_hash_memory_kib=8, password_hash_parallelism=1)


class TestPasswordHashService:
    """
    @class TestPasswordHashService
    @story US-SEC01-013
    @subtask ST-SEC01-013-BE-06
    @owasp A02 AC-SEC-PLT-07
    In plain words: the unit tests of this piece (the security case of AC-SEC-PLT-07 is in the credential storage test).
    """

    def test_hash_is_argon2id_and_does_not_hold_the_password(self):
        """
        @tc -
        @story US-SEC01-013
        """
        stored = PasswordHashService(FAST).hash("correct horse battery")
        assert stored.startswith("$argon2id$") and "correct horse" not in stored
        assert re.fullmatch(r"\$argon2id\$v=19\$m=8,t=1,p=1\$[A-Za-z0-9+/]+\$[A-Za-z0-9+/]+", stored)

    def test_the_same_password_gives_two_different_hashes(self):
        """
        @tc -
        @story US-SEC01-013
        In plain words: every hash has its own random salt.
        """
        svc = PasswordHashService(FAST)
        assert svc.hash("same-password-1") != svc.hash("same-password-1")

    def test_right_password_verifies_and_wrong_ones_do_not(self):
        """
        @tc -
        @story US-SEC01-013
        """
        svc = PasswordHashService(FAST)
        stored = svc.hash("right-password-1")
        assert svc.verify("right-password-1", stored) is True
        assert svc.verify("wrong-password-1", stored) is False
        assert svc.verify("RIGHT-PASSWORD-1", stored) is False
        assert svc.verify("right-password-1 ", stored) is False

    @pytest.mark.parametrize("stored", [None, "", "not a hash", "$argon2id$broken", "$2b$12$abcdefghijklmnopqrstuuvwxyz0123456789ABCDEFGHIJKLMNO"])
    def test_unknown_account_or_damaged_hash_is_false_and_does_not_raise(self, stored):
        """
        @tc -
        @story US-SEC01-013
        In plain words: an unknown account still does the work of a check and answers False.
        """
        assert PasswordHashService(FAST).verify("whatever-password", stored) is False

    def test_a_dummy_check_does_not_accept_the_dummy_password(self):
        """
        @tc -
        @story US-SEC01-013
        """
        assert PasswordHashService(FAST).verify("dummy-password-for-equal-time", None) is False

    @pytest.mark.parametrize("bad", ["", None, 5, "x" * (MAX_PASSWORD_CHARS + 1)])
    def test_a_bad_password_is_not_hashed(self, bad):
        """
        @tc -
        @story US-SEC01-013
        """
        with pytest.raises(ValueError):
            PasswordHashService(FAST).hash(bad)  # type: ignore[arg-type]

    def test_verify_of_an_oversize_password_is_false(self):
        """
        @tc -
        @story US-SEC01-013
        In plain words: a huge text cannot be used to burn CPU, and it never matches.
        """
        svc = PasswordHashService(FAST)
        assert svc.verify("x" * (MAX_PASSWORD_CHARS + 1), svc.hash("x" * 20)) is False

    def test_needs_rehash_when_the_settings_became_stronger(self):
        """
        @tc -
        @story US-SEC01-013
        """
        old = PasswordHashService(FAST).hash("a-long-enough-password")
        stronger = SecuritySettings(environment="test", password_hash_time_cost=2, password_hash_memory_kib=16, password_hash_parallelism=1)
        assert PasswordHashService(FAST).needs_rehash(old) is False
        assert PasswordHashService(stronger).needs_rehash(old) is True
        assert PasswordHashService(FAST).needs_rehash("garbage") is True

    def test_production_defaults_meet_the_owasp_minimum(self):
        """
        @tc -
        @story US-SEC01-013
        In plain words: at least 19 MiB of memory, 2 passes and 1 lane when no setting is given.
        """
        s = SecuritySettings(environment="test")
        assert s.password_hash_memory_kib >= 19 * 1024 and s.password_hash_time_cost >= 2 and s.password_hash_parallelism >= 1
