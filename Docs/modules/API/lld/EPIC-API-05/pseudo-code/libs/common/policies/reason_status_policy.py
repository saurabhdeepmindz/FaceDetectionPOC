"""
@file     libs/common/policies/reason_status_policy.py
@module   Access control
@description
  Reply envelope, status codes and the fixed list of reason codes.
  In plain words: Reply envelope, status codes and the fixed list of reason codes. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-05/pseudo-code/libs/common/policies/reason_status_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API05-001
@subtask  ST-API05-001-BE-02
@contract C-API05-01
"""

class ReasonStatusPolicy:
    """
    @class ReasonStatusPolicy
    @story US-API05-001
    @subtask ST-API05-001-BE-02
    @contract C-API05-01
    In plain words: Reply envelope, status codes and the fixed list of reason codes.
    @dependencies ReasonCode
    Class RTM: US-API05-001 | ST-API05-001-BE-02 | C-API05-01
    """

    def status_for(self):
        """
        @method ReasonStatusPolicy.status_for
        @story US-API05-001
        """
        # TODO: step 1: Look up the code: 400 `INVALID_IMAGE`; 401 `UNAUTHORIZED`; 403 `FORBIDDEN`; 404 `NOT_FOUND`; 413; 422 for every quality, gate and spoof code; 429 `RATE_LIMITED`; 503 `SERVICE_UNAVAILABLE`; `TENANT_SUSPENDED` and `ALLOWANCE_EXCEEDED` as 403 (suggested; Annex D.2 does not say, section 11 point 2). (uses `ReasonCode`)
        raise NotImplementedError

    def person_text_for(self):
        """
        @method ReasonStatusPolicy.person_text_for
        @story US-API05-001
        """
        # TODO: steps of ReasonStatusPolicy.person_text_for as the LLD slice describes them
        raise NotImplementedError

    def is_known(self):
        """
        @method ReasonStatusPolicy.is_known
        @story US-API05-001
        """
        # TODO: steps of ReasonStatusPolicy.is_known as the LLD slice describes them
        raise NotImplementedError

