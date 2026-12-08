"""
@file     apps/recognition_api/presenters/reply_envelope_presenter.py
@module   Access control
@description
  Reply envelope, status codes and the fixed list of reason codes.
  In plain words: Reply envelope, status codes and the fixed list of reason codes. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-05/pseudo-code/apps/recognition_api/presenters/reply_envelope_presenter.py
@lld-synced v0.1
@status   pseudo
@story    US-API05-001
@subtask  ST-API05-001-BE-06
@contract C-API05-01
"""

class ReplyEnvelopePresenter:
    """
    @class ReplyEnvelopePresenter
    @story US-API05-001
    @subtask ST-API05-001-BE-06
    @contract C-API05-01
    @owasp A02 AC-SEC-API-05-11
    In plain words: Reply envelope, status codes and the fixed list of reason codes.
    @dependencies LogMaskingService.filter, ReasonStatusPolicy.is_known, ReasonStatusPolicy.person_text_for, ReplyEnvelopeSchema
    Class RTM: US-API05-001 | ST-API05-001-BE-06 | C-API05-01 | A02 AC-SEC-API-05-11
    """

    def ok(self):
        """
        @method ReplyEnvelopePresenter.ok
        @story US-API05-001
        """
        # TODO: step 1: Take the typed result of the router and the request id. (uses `ReplyEnvelopeSchema`, `LogMaskingService.filter`)
        # TODO: step 2: `_allow_fields`: copy only fields on the allow-list of the call's response schema (no secret, image, template, token). Control (A02, AC-SEC-API-05-11). (uses `ReplyEnvelopeSchema`, `LogMaskingService.filter`)
        # TODO: step 3: Return `request_id`, `outcome`, `data`, `error` = null. (uses `ReplyEnvelopeSchema`, `LogMaskingService.filter`)
        raise NotImplementedError

    def rejected(self):
        """
        @method ReplyEnvelopePresenter.rejected
        @story US-API05-001
        """
        # TODO: No image, template, key secret, password or token in any reply or log line
        raise NotImplementedError

    def error(self):
        """
        @method ReplyEnvelopePresenter.error
        @story US-API05-001
        """
        # TODO: step 1: Take the code, message, hint and optional `data` (signals). (uses `ReasonStatusPolicy.is_known`, `ReasonStatusPolicy.person_text_for`)
        # TODO: step 2: Check the code with `ReasonStatusPolicy.is_known`; an unknown code becomes `SERVICE_UNAVAILABLE` and is logged. (uses `ReasonStatusPolicy.is_known`, `ReasonStatusPolicy.person_text_for`)
        # TODO: step 3: Return `outcome` rejected or error, `data`, and `error` = code, message, hint. Control (A05, AC-SEC-API-05-09): never stack, query, path or library names. (uses `ReasonStatusPolicy.is_known`, `ReasonStatusPolicy.person_text_for`)
        raise NotImplementedError

    def _allow_fields(self):
        """
        @method ReplyEnvelopePresenter._allow_fields
        @story US-API05-001
        """
        # TODO: No image, template, key secret, password or token in any reply or log line
        raise NotImplementedError

