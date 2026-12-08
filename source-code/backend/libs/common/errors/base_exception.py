"""
@file     libs/common/errors/base_exception.py
@module   Error handling
@description
  The one base of every rejection the API raises on purpose: a reason code, an HTTP status, a fixed
  message and an optional hint (contract C-SEC01-01).
  In plain words: every deliberate refusal has a fixed code, status and message, so the error body never
  carries text from inside the server.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/errors/base_exception.py
@lld-synced v0.1
@status   built
@story    US-SEC01-026
@subtask  ST-SEC01-026-BE-02
@contract C-SEC01-01
"""


class BaseApiException(Exception):
    """
    @class BaseApiException
    @story US-SEC01-026
    @subtask ST-SEC01-026-BE-02
    @contract C-SEC01-01
    In plain words: base of the deliberate refusals; subclasses set `code`, `http_status` and `message`.
    @dependencies none
    Class RTM: US-SEC01-026 | ST-SEC01-026-BE-02 | C-SEC01-01
    """

    code: str = "INTERNAL_ERROR"
    http_status: int = 500
    message: str = "The service could not complete the request."

    def __init__(self, hint: str | None = None) -> None:
        """
        @method BaseApiException.__init__
        @story US-SEC01-026
        Keeps the optional hint (a fixed, caller-safe sentence). The exception text is the code only,
        so `str(exc)` can never carry an inner message, path or query.
        """
        super().__init__(self.code)
        self.hint = hint
