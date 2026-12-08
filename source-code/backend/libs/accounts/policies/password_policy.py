"""
@file     libs/accounts/policies/password_policy.py
@module   Session and credentials
@description
  Rules for a new password: at least 12 characters, not the user name, not one of the last 5, not on the common list.
  In plain words: a password that is short, equals the user name, repeats a recent one or is on the common list is refused; the refusal states which rule.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/policies/password_policy.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-04
@owasp   A07 AC-SEC-PLT-37
"""
from libs.accounts.policies.common_password_policy import CommonPasswordPolicy
from libs.accounts.services.password_hash_service import MAX_PASSWORD_CHARS, PasswordHashService
from libs.common import InvalidRequestException

MIN_LENGTH = 12
HISTORY_SIZE = 5
FIELD = "password"
HINTS = {
    "min_length_12": f"The password must have at least {MIN_LENGTH} characters.",
    "max_length_1024": f"The password must have at most {MAX_PASSWORD_CHARS} characters.",
    "not_the_user_name": "The password must not be the same as the user name.",
    "not_one_of_last_5": f"The password must not be one of the last {HISTORY_SIZE} passwords used.",
    "needs_letter_and_digit": "The password must have at least one letter and one digit.",
    "common_password": "The password is on the list of common or breached passwords; choose another.",
}


def _refusal(rule: str) -> InvalidRequestException:
    return InvalidRequestException([(FIELD, rule)], HINTS[rule])


class PasswordPolicy:
    """
    @class PasswordPolicy
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-04
    @owasp A07 AC-SEC-PLT-37
    In plain words: checks a new password against the length, user name, history and common-list rules.
    @dependencies CommonPasswordPolicy.is_common, PasswordHashService.verify, PasswordHistoryRepository.last_hashes (caller passes the hashes)
    Class RTM: US-SEC01-014 | ST-SEC01-014-BE-04 | no contract | A07 AC-SEC-PLT-37
    """

    def __init__(self, hasher: PasswordHashService, common: CommonPasswordPolicy | None = None) -> None:
        self._hasher = hasher
        self._common = common if common is not None else CommonPasswordPolicy()

    def check(self, new_password: object, history_hashes: list, username: str) -> None:
        """
        @method PasswordPolicy.check
        @story US-SEC01-014
        Returns nothing when the password is allowed; otherwise raises INVALID_REQUEST naming the rule. The cheap
        rules run first, the hash comparisons last. The password and the hashes are never put in the refusal.
        """
        if not isinstance(new_password, str) or len(new_password) < MIN_LENGTH:
            raise _refusal("min_length_12")
        if len(new_password) > MAX_PASSWORD_CHARS:
            raise _refusal("max_length_1024")
        if new_password.strip().lower() == str(username or "").strip().lower():
            raise _refusal("not_the_user_name")
        if self.is_common(new_password):
            raise _refusal("common_password")
        for stored in list(history_hashes or [])[:HISTORY_SIZE]:
            if isinstance(stored, str) and stored and self._hasher.verify(new_password, stored):
                raise _refusal("not_one_of_last_5")
        if not (any(c.isalpha() for c in new_password) and any(c.isdigit() for c in new_password)):
            raise _refusal("needs_letter_and_digit")

    def is_common(self, password: object) -> bool:
        """
        @method PasswordPolicy.is_common
        @story US-SEC01-014
        True when the password is on the common list.
        """
        return self._common.is_common(password)
