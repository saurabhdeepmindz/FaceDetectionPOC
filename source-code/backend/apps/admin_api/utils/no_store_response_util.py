"""
@file     apps/admin_api/utils/no_store_response_util.py
@module   Session and credentials
@description
  Marks a reply as one the browser and proxies must not keep.
  In plain words: used by the replies that carry a password step, a secret or a session.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/utils/no_store_response_util.py
@lld-synced v0.1
@status   built
@story    US-LGN01-008
@subtask  ST-LGN01-008-BE-09
@contract C-LGN01-07, C-LGN01-08
@owasp   A02 AC-SEC-LGN-01-14
"""
from typing import Any

HEADERS = {"Cache-Control": "no-store", "Pragma": "no-cache"}


class NoStoreResponseUtil:
    """
    @class NoStoreResponseUtil
    @story US-LGN01-008
    @subtask ST-LGN01-008-BE-09
    @contract C-LGN01-07, C-LGN01-08
    @owasp A02 AC-SEC-LGN-01-14
    In plain words: `apply(response)` sets Cache-Control no-store and Pragma no-cache and gives the response back.
    @dependencies none
    Class RTM: US-LGN01-008 | ST-LGN01-008-BE-09 | C-LGN01-07, C-LGN01-08 | A02 AC-SEC-LGN-01-14
    """

    @staticmethod
    def apply(response: Any) -> Any:
        """
        @method NoStoreResponseUtil.apply
        @story US-LGN01-008
        Sets the headers on the response (an earlier value of the same header is replaced).
        """
        for name, value in HEADERS.items():
            response.headers[name] = value
        return response
