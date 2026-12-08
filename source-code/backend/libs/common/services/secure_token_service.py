"""
@file     libs/common/services/secure_token_service.py
@module   Credential storage
@description
  Tokens and one-time values from the secure random source only.
  In plain words: every token, session value, reset link value and challenge id comes from `secrets`, never from `random`.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/secure_token_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-013
@subtask  ST-SEC01-013-BE-01
"""
import secrets

MIN_BYTES = 16
MAX_BYTES = 256
MIN_DIGITS = 6
MAX_DIGITS = 64


class SecureTokenService:
    """
    @class SecureTokenService
    @story US-SEC01-013
    @subtask ST-SEC01-013-BE-01
    @owasp A02 AC-SEC-PLT-11
    In plain words: over `secrets`; `new_digits` for the second-factor challenge id; minimum length enforced.
    @dependencies none
    Class RTM: US-SEC01-013 | ST-SEC01-013-BE-01 | no contract | A02 AC-SEC-PLT-11
    """

    def new_token(self, nbytes: int = 32) -> str:
        """
        @method SecureTokenService.new_token
        @story US-SEC01-013
        Returns a URL-safe random token of `nbytes` random bytes (at least 16, at most 256).
        """
        self._check(nbytes, MIN_BYTES, MAX_BYTES, "nbytes")
        return secrets.token_urlsafe(nbytes)

    def new_digits(self, n: int) -> str:
        """
        @method SecureTokenService.new_digits
        @story US-SEC01-013
        Returns `n` random decimal digits (at least 6, at most 64); leading zeros are kept.
        """
        self._check(n, MIN_DIGITS, MAX_DIGITS, "n")
        return "".join(secrets.choice("0123456789") for _ in range(n))

    @staticmethod
    def _check(value: int, low: int, high: int, name: str) -> None:
        if isinstance(value, bool) or not isinstance(value, int) or not low <= value <= high:
            raise ValueError(f"{name} must be a whole number from {low} to {high}")
