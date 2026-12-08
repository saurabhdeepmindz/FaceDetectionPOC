"""
@file     libs/accounts/services/password_hash_service.py
@module   Session and credentials
@description
  Hashes and checks passwords with Argon2id and a random salt; parameters come from settings.
  In plain words: a password is stored only as an Argon2id hash; a check never tells why it failed.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/services/password_hash_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-013
@subtask  ST-SEC01-013-BE-06
@owasp   A02 AC-SEC-PLT-07
"""
from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerificationError, VerifyMismatchError

from config.security_settings import SecuritySettings

MAX_PASSWORD_CHARS = 1024  # a longer text is never hashed: it would be a cheap way to burn CPU


class PasswordHashService:
    """
    @class PasswordHashService
    @story US-SEC01-013
    @subtask ST-SEC01-013-BE-06
    @owasp A02 AC-SEC-PLT-07
    In plain words: Argon2id with a salt of its own for every hash; the parameters are settings.
    @dependencies argon2-cffi, SecuritySettings
    Class RTM: US-SEC01-013 | ST-SEC01-013-BE-06 | no contract | A02 AC-SEC-PLT-07
    """

    def __init__(self, settings: SecuritySettings | None = None) -> None:
        s = settings if settings is not None else SecuritySettings.from_environment()
        self._hasher = PasswordHasher(
            time_cost=s.password_hash_time_cost, memory_cost=s.password_hash_memory_kib, parallelism=s.password_hash_parallelism
        )
        self._dummy: str | None = None

    def hash(self, password: str) -> str:
        """
        @method PasswordHashService.hash
        @story US-SEC01-013
        Returns the encoded Argon2id hash (algorithm, parameters, salt and digest in one text).
        """
        if not isinstance(password, str) or not password or len(password) > MAX_PASSWORD_CHARS:
            raise ValueError("password length")
        return self._hasher.hash(password)

    def verify(self, password: str, stored: str | None) -> bool:
        """
        @method PasswordHashService.verify
        @story US-SEC01-013
        True only for the right password. An unknown account (stored is None), a damaged hash and a wrong
        password all return False after the same amount of work, so the time does not tell them apart.
        """
        if not isinstance(password, str) or not password or len(password) > MAX_PASSWORD_CHARS:
            password = "x"
            stored = None
        target = stored if isinstance(stored, str) and stored else self._dummy_hash()
        try:
            self._hasher.verify(target, password)
        except (VerifyMismatchError, VerificationError, InvalidHashError):
            return False
        return stored is not None and target == stored

    def needs_rehash(self, stored: str) -> bool:
        """
        @method PasswordHashService.needs_rehash
        @story US-SEC01-013
        True when the stored hash was made with weaker parameters than the settings now ask (rehash on sign-in).
        """
        try:
            return self._hasher.check_needs_rehash(stored)
        except (InvalidHashError, VerificationError):
            return True

    def _dummy_hash(self) -> str:
        if self._dummy is None:
            self._dummy = self._hasher.hash("dummy-password-for-equal-time")
        return self._dummy
