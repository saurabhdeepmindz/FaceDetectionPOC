"""
@file     apps/admin_api/presenters/auth/auth_presenter.py
@module   Access control
@description
  AuthPresenter: the replies of the sign-in call.
  In plain words: after a right password only mfa_required is shown (no session, no account data); a refusal has one shape for a wrong username, a wrong password and a locked account.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/presenters/auth/auth_presenter.py
@lld-synced v0.1
@status   built
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-03
@contract C-LGN01-01
"""
from apps.admin_api.presenters.base_presenter import BasePresenter
from libs.accounts import InvalidCredentialsException


class AuthPresenter(BasePresenter):
    """
    @class AuthPresenter
    @story US-LGN01-001
    @subtask ST-LGN01-001-BE-03
    @contract C-LGN01-01
    @owasp A07 AC-SEC-LGN-01-02
    In plain words: `present_step_one()` is `{"mfa_required": true}` and nothing else. `present_failure(attempts_left)` is the same body for every
    cause; `attempts_left` is added only when the caller passes a number (the service passes none for an unknown or locked account, so the shapes are alike).
    @dependencies BasePresenter, InvalidCredentialsException
    Class RTM: US-LGN01-001 | ST-LGN01-001-BE-03 | C-LGN01-01 | A07 AC-SEC-LGN-01-02
    """

    def present_step_one(self) -> dict:
        """The only fact the caller learns after step 1."""
        return {"mfa_required": True}

    def present_failure(self, attempts_left: int | None = None) -> dict:
        """The one refusal body; never says which of username or password was wrong, nor that an account is locked."""
        body = {"code": InvalidCredentialsException.code, "message": InvalidCredentialsException.message}
        if isinstance(attempts_left, int) and not isinstance(attempts_left, bool) and attempts_left >= 0:
            body["attempts_left"] = attempts_left
        return body

    def present_code_failure(self, attempts_left: int | None = None) -> dict:
        """The refusal of a wrong or used code: its own code and text, with the attempts left when known."""
        body = {"code": "INVALID_CODE", "message": "The code is not correct."}
        if isinstance(attempts_left, int) and not isinstance(attempts_left, bool) and attempts_left >= 0:
            body["attempts_left"] = attempts_left
        return body

    def present_signed_in(self, role: object, redirect_to: str) -> dict:
        """After step 2: the role name and the page to open; the session itself travels only in cookies."""
        return {"role": getattr(role, "name", str(role)).lower(), "redirect_to": redirect_to}
