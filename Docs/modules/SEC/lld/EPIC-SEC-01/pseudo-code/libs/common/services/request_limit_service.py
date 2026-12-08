"""
@file     libs/common/services/request_limit_service.py
@module   Input handling
@description
  Input handling: size, page and rate limits.
  In plain words: Input handling: size, page and rate limits. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/request_limit_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-011
@subtask  ST-SEC01-011-BE-01
@contract C-SEC01-01
"""

class RequestLimitService:
    """
    @class RequestLimitService
    @story US-SEC01-011
    @subtask ST-SEC01-011-BE-01
    @contract C-SEC01-01
    @owasp A04 AC-SEC-PLT-15
    In plain words: Input handling: size, page and rate limits.
    @dependencies none
    Class RTM: US-SEC01-011 | ST-SEC01-011-BE-01 | C-SEC01-01 | A04 AC-SEC-PLT-15
    """

    def check_content_length(self, header, cap):
        """
        @method RequestLimitService.check_content_length
        @story US-SEC01-011
        """
        # TODO: Oversize image is refused with 413 before decoding (second code)
        raise NotImplementedError

    def counting_stream(self, stream, cap):
        """
        @method RequestLimitService.counting_stream
        @story US-SEC01-011
        """
        # TODO: Oversize image is refused with 413 before decoding (second code)
        raise NotImplementedError

    def cap_decompressed(self, stream, cap):
        """
        @method RequestLimitService.cap_decompressed
        @story US-SEC01-011
        """
        # TODO: Oversize image is refused with 413 before decoding (second code)
        raise NotImplementedError

    def cap_page_size(self, limit):
        """
        @method RequestLimitService.cap_page_size
        @story US-SEC01-011
        """
        # TODO: Oversize image is refused with 413 before decoding (second code)
        raise NotImplementedError

