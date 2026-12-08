"""
@file     libs/accounts/errors/link_invalid_exception.py
@module   Session and credentials
@description
  LinkInvalidException.
  In plain words: the one answer for a link that is unknown, used, cancelled, expired, malformed or of a person who is gone: 410 LINK_INVALID.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/errors/link_invalid_exception.py
@lld-synced v0.1
@status   built
@story    US-LGN01-007
@subtask  ST-LGN01-007-BE-10
@contract C-LGN01-06
"""
from libs.common import BaseApiException


class LinkInvalidException(BaseApiException):
    """
    @class LinkInvalidException
    @story US-LGN01-007
    @subtask ST-LGN01-007-BE-10
    @contract C-LGN01-06
    @owasp A07 AC-SEC-LGN-01-07
    In plain words: code LINK_INVALID, HTTP 410, one fixed sentence that does not say which of the reasons it was.
    @dependencies BaseApiException
    Class RTM: US-LGN01-007 | ST-LGN01-007-BE-10 | C-LGN01-06 | A07 AC-SEC-LGN-01-07
    """

    code = "LINK_INVALID"
    http_status = 410
    message = "The link is not valid or has expired."
