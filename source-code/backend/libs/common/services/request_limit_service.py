"""
@file     libs/common/services/request_limit_service.py
@module   Input handling
@description
  Limits of a request: the declared length, the bytes counted while they arrive, the size after decompression, and the page size.
  In plain words: a body or a page over its cap is refused before it is read in full, and a compressed bomb is stopped at the cap.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/request_limit_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-011
@subtask  ST-SEC01-011-BE-01
@contract C-SEC01-01
@owasp   A04 AC-SEC-PLT-15
"""
import zlib
from collections.abc import AsyncIterable, AsyncIterator, Iterable, Iterator

from config.security_settings import SecuritySettings
from libs.common.errors.invalid_request_exception import InvalidRequestException
from libs.common.errors.payload_too_large_exception import PayloadTooLargeException

DEFAULT_PAGE_SIZE = 50


class RequestLimitService:
    """
    @class RequestLimitService
    @story US-SEC01-011
    @subtask ST-SEC01-011-BE-01
    @contract C-SEC01-01
    @owasp A04 AC-SEC-PLT-15
    In plain words: four small checks used by the request middleware and the list routes. `check_content_length`
    refuses a declared length over the cap (413) before any byte is read; `counting_stream` and `acounting_stream`
    count the bytes while they arrive and raise 413 at the cap (a sender that lies about the length is still stopped);
    `cap_decompressed` inflates a gzip or zlib body but never more than the cap (a bomb is refused, damaged data is
    a 400); `cap_page_size` holds a page size to the setting `max_page_size`.
    @dependencies PayloadTooLargeException, InvalidRequestException, SecuritySettings
    Class RTM: US-SEC01-011 | ST-SEC01-011-BE-01 | C-SEC01-01 | A04 AC-SEC-PLT-15
    """

    def __init__(self, settings: SecuritySettings | None = None) -> None:
        s = settings if settings is not None else SecuritySettings.from_environment()
        self._max_page = s.max_page_size

    def check_content_length(self, header: object, cap: int) -> int | None:
        """
        @method RequestLimitService.check_content_length
        @story US-SEC01-011
        None when there is no header (the byte count then guards the body). A value that is not a plain whole
        number is a 400; a number over the cap is a 413.
        """
        self._cap(cap)
        if header is None:
            return None
        text = header.decode("ascii", "replace") if isinstance(header, bytes) else header
        if not isinstance(text, str) or not text.isascii() or not text.isdigit() or len(text) > 18:
            raise InvalidRequestException([("Content-Length", "format")])
        length = int(text)
        if length > cap:
            raise PayloadTooLargeException()
        return length

    def counting_stream(self, stream: Iterable[bytes], cap: int) -> Iterator[bytes]:
        """
        @method RequestLimitService.counting_stream
        @story US-SEC01-011
        Passes the chunks on and raises PayloadTooLargeException as soon as the total goes over the cap.
        """
        self._cap(cap)
        total = 0
        for chunk in stream:
            total += len(chunk)
            if total > cap:
                raise PayloadTooLargeException()
            yield chunk

    async def acounting_stream(self, stream: AsyncIterable[bytes], cap: int) -> AsyncIterator[bytes]:
        """
        @method RequestLimitService.acounting_stream
        @story US-SEC01-011
        The same as `counting_stream` for an async source (the request body of the web server).
        """
        self._cap(cap)
        total = 0
        async for chunk in stream:
            total += len(chunk)
            if total > cap:
                raise PayloadTooLargeException()
            yield chunk

    def cap_decompressed(self, stream: Iterable[bytes], cap: int) -> bytes:
        """
        @method RequestLimitService.cap_decompressed
        @story US-SEC01-011
        Inflates gzip or zlib data in pieces and stops with 413 the moment the output would pass the cap, so a
        small file that expands a thousand times never fills the memory.
        """
        self._cap(cap)
        inflater, out, size = zlib.decompressobj(wbits=47), [], 0
        try:
            for chunk in stream:
                data = chunk
                while data:
                    piece = inflater.decompress(data, cap - size + 1)
                    size += len(piece)
                    if size > cap:
                        raise PayloadTooLargeException()
                    out.append(piece)
                    data = inflater.unconsumed_tail
            tail = inflater.flush()
        except zlib.error:
            raise InvalidRequestException([("body", "damaged")]) from None
        size += len(tail)
        if size > cap or not inflater.eof:
            if size > cap:
                raise PayloadTooLargeException()
            raise InvalidRequestException([("body", "damaged")])
        return b"".join(out) + tail

    def cap_page_size(self, limit: object, default: int = DEFAULT_PAGE_SIZE) -> int:
        """
        @method RequestLimitService.cap_page_size
        @story US-SEC01-011
        None gives the default; a whole number from 1 up is held to `max_page_size`; anything else (zero, negative,
        text, a float, a boolean) is a 400.
        """
        if limit is None:
            return min(default, self._max_page)
        if isinstance(limit, bool) or not isinstance(limit, int) or limit < 1:
            raise InvalidRequestException([("limit", "range")])
        return min(limit, self._max_page)

    @staticmethod
    def _cap(cap: int) -> None:
        if isinstance(cap, bool) or not isinstance(cap, int) or cap < 0:
            raise ValueError("the cap must be a whole number of bytes")
