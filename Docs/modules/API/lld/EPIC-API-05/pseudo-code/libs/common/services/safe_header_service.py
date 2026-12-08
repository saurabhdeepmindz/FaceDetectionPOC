"""
@file     libs/common/services/safe_header_service.py
@module   Audit and logging
@description
  Body size, gzip and safe header values.
  In plain words: Body size, gzip and safe header values. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-05/pseudo-code/libs/common/services/safe_header_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API05-004
@subtask  ST-API05-004-BE-04
@contract C-API05-04
"""

class SafeHeaderService:
    """
    @class SafeHeaderService
    @story US-API05-004
    @subtask ST-API05-004-BE-04
    @contract C-API05-04
    @owasp A03 AC-SEC-API-05-18
    In plain words: Body size, gzip and safe header values.
    @dependencies none
    Class RTM: US-API05-004 | ST-API05-004-BE-04 | C-API05-04 | A03 AC-SEC-API-05-18
    """

    def clean_request_id(self):
        """
        @method SafeHeaderService.clean_request_id
        @story US-API05-004
        """
        # TODO: step 1: Accept a value of up to 64 characters from `A-Z a-z 0-9 - _ .` only (suggested rule, Appendix B 9 of EPIC-API-06).
        # TODO: step 2: Control (A03, AC-SEC-API-05-18): anything else (line break, too long, other characters) is replaced by a generated id; no extra header or log line can appear.
        raise NotImplementedError

    def clean_idempotency_key(self):
        """
        @method SafeHeaderService.clean_idempotency_key
        @story US-API05-004
        """
        # TODO: step 1: Same rule, up to 64 characters.
        # TODO: step 2: An unsafe `Idempotency-Key` is refused with 400 naming the header (a replaced key would make a repeat look new).
        raise NotImplementedError

