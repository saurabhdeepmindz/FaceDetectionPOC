"""
@file     libs/common/services/mail_header_service.py
@module   Input handling
@description
  Builds the To and Subject header values of an e-mail. The address must be one plain address; a line
  break, a second recipient or a display-name form is refused. The subject loses its control characters.
  In plain words: returns safe header values; refuses an address with a line break or a second recipient.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/mail_header_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-006
@subtask  ST-SEC01-006-BE-03
"""
import re

from libs.common.errors.invalid_request_exception import InvalidRequestException
from libs.common.services.line_break_sanitizer_service import LineBreakSanitizerService

# One plain address: no space, comma, semicolon, angle bracket, quote or control character.
_ADDRESS = re.compile(r"[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]{1,64}@[A-Za-z0-9](?:[A-Za-z0-9.-]{0,251}[A-Za-z0-9])?\Z")
_MAX_ADDRESS = 254
_MAX_SUBJECT = 200


class MailHeaderService:
    """
    @class MailHeaderService
    @story US-SEC01-006
    @subtask ST-SEC01-006-BE-03
    In plain words: returns safe header values; refuses an address with a line break or a second recipient.
    @dependencies LineBreakSanitizerService, InvalidRequestException
    Class RTM: US-SEC01-006 | ST-SEC01-006-BE-03 | no contract
    """

    def __init__(self, sanitizer: LineBreakSanitizerService | None = None) -> None:
        """
        @method MailHeaderService.__init__
        @story US-SEC01-006
        """
        self._sanitizer = sanitizer or LineBreakSanitizerService()

    def build(self, to: str, subject: str) -> dict[str, str]:
        """
        @method MailHeaderService.build
        @story US-SEC01-006
        Returns {"To": address, "Subject": text}. Raises InvalidRequestException for an address that
        is not exactly one plain address; the value is not echoed.
        """
        address = to if isinstance(to, str) else ""
        if len(address) > _MAX_ADDRESS or not _ADDRESS.match(address):
            raise InvalidRequestException([("to", "single_plain_address")])
        text = self._sanitizer.clean(subject)[:_MAX_SUBJECT]
        return {"To": address, "Subject": text}
