"""
@file     libs/api_keys/services/presented_key_service.py
@module   Audit and logging
@description
  Check a presented key: hash, scope, cache, last used, refusals.
  In plain words: Check a presented key: hash, scope, cache, last used, refusals. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@lld-file docs/modules/TEN/lld/EPIC-TEN-05/LLD-EPIC-TEN-05-api-keys-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-05/pseudo-code/libs/api_keys/services/presented_key_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN05-004
@subtask  ST-TEN05-004-BE-01
@contract C-TEN05-07
"""

class PresentedKeyService:
    """
    @class PresentedKeyService
    @story US-TEN05-004
    @subtask ST-TEN05-004-BE-01
    @contract C-TEN05-07
    @owasp A02 AC-SEC-TEN-12-14
    In plain words: Check a presented key: hash, scope, cache, last used, refusals.
    @dependencies none
    Class RTM: US-TEN05-004 | ST-TEN05-004-BE-01 | C-TEN05-07 | A02 AC-SEC-TEN-12-14
    """

    def parse(self):
        """
        @method PresentedKeyService.parse
        @story US-TEN05-004
        """
        # TODO: A key is accepted only in the request header, never in the address or query text, and is not written to any access log
        raise NotImplementedError

