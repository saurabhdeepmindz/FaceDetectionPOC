"""
@file     libs/accounts/errors/password_rejected_exception.py
@module   Session and credentials
@description
  The refusal of a new password that breaks a rule.
  In plain words: code PASSWORD_REJECTED, HTTP 422, and the name of the rule that was broken (never the password).
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/errors/password_rejected_exception.py
@lld-synced v0.1
@status   built
@story    US-LGN01-008
@subtask  ST-LGN01-008-BE-08
@contract C-LGN01-07
"""
from libs.common import BaseApiException

RULES = ("min_length_12", "max_length_1024", "not_the_user_name", "not_one_of_last_5", "common_password", "needs_letter_and_digit", "same_as_repeat")


class PasswordRejectedException(BaseApiException):
    """
    @class PasswordRejectedException
    @story US-LGN01-008
    @subtask ST-LGN01-008-BE-08
    @contract C-LGN01-07
    In plain words: code PASSWORD_REJECTED, HTTP 422. `rule` names the broken rule (one of RULES) so the screen can show the matching sentence; the password is never kept.
    @dependencies BaseApiException
    Class RTM: US-LGN01-008 | ST-LGN01-008-BE-08 | C-LGN01-07 | no security tag
    """

    code = "PASSWORD_REJECTED"
    http_status = 422
    message = "The password does not meet the rules."

    def __init__(self, rule: str, hint: str | None = None) -> None:
        if rule not in RULES:
            raise ValueError("rule must be one of " + ", ".join(RULES))
        super().__init__(hint)
        self.rule = rule
        self.issues = [{"field": "new_password", "rule": rule}]  # the standard body lists it under `fields`
