"""
@file     apps/recognition_api/utils/error_handler_util.py
@module   Access control
@description
  Reply envelope, status codes and the fixed list of reason codes.
  In plain words: Reply envelope, status codes and the fixed list of reason codes. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-05/pseudo-code/apps/recognition_api/utils/error_handler_util.py
@lld-synced v0.1
@status   pseudo
@story    US-API05-001
@subtask  ST-API05-001-BE-07
@contract C-API05-01
"""

class ErrorHandlerUtil:
    """
    @class ErrorHandlerUtil
    @story US-API05-001
    @subtask ST-API05-001-BE-07
    @contract C-API05-01
    @owasp A05 AC-SEC-API-05-09
    In plain words: Reply envelope, status codes and the fixed list of reason codes.
    @dependencies LogMaskingService.filter, ReasonStatusPolicy.status_for, ReplyEnvelopePresenter.error
    Class RTM: US-API05-001 | ST-API05-001-BE-07 | C-API05-01 | A05 AC-SEC-API-05-09
    """

    def handle_app_exception(self):
        """
        @method ErrorHandlerUtil.handle_app_exception
        @story US-API05-001
        """
        # TODO: step 1: Read `code` and `data` from the `BaseApiException`. (uses `ReasonStatusPolicy.status_for`, `ReplyEnvelopePresenter.error`)
        # TODO: step 2: Get the HTTP status from `ReasonStatusPolicy.status_for` (422 for a refused check, 200 is never used for an exception). (uses `ReasonStatusPolicy.status_for`, `ReplyEnvelopePresenter.error`)
        # TODO: step 3: Build the body with `ReplyEnvelopePresenter.error`. (uses `ReasonStatusPolicy.status_for`, `ReplyEnvelopePresenter.error`)
        raise NotImplementedError

    def handle_unknown(self):
        """
        @method ErrorHandlerUtil.handle_unknown
        @story US-API05-001
        """
        # TODO: step 1: Log the exception with the request id (masked). (uses `ReplyEnvelopePresenter.error`, `LogMaskingService.filter`)
        # TODO: step 2: Control (A05): return the standard 503 or 500 body with no internal text; an unknown route returns the standard `NOT_FOUND` body. (uses `ReplyEnvelopePresenter.error`, `LogMaskingService.filter`)
        raise NotImplementedError

