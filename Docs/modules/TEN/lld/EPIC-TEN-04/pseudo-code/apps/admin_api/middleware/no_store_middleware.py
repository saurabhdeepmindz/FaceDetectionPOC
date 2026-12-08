"""
@file     apps/admin_api/middleware/no_store_middleware.py
@module   Platform security
@description
  NoStoreMiddleware add /admin/v1/sites* to the sensitive route list.
  In plain words: NoStoreMiddleware add /admin/v1/sites* to the sensitive route list. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@lld-file docs/modules/TEN/lld/EPIC-TEN-04/LLD-EPIC-TEN-04-sites-and-groups-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-04/pseudo-code/apps/admin_api/middleware/no_store_middleware.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN04-001
@subtask  ST-TEN04-001-BE-07
@contract C-TEN04-01
"""

class NoStoreMiddleware:
    """
    @class NoStoreMiddleware
    @story US-TEN04-001
    @subtask ST-TEN04-001-BE-07
    @contract C-TEN04-01
    In plain words: NoStoreMiddleware add /admin/v1/sites* to the sensitive route list.
    @dependencies none
    Class RTM: US-TEN04-001 | ST-TEN04-001-BE-07 | C-TEN04-01
    """

    def run(self):
        """
        @method NoStoreMiddleware.run
        @story US-TEN04-001
        """
        # TODO: steps of NoStoreMiddleware.run as the LLD slice describes them
        raise NotImplementedError

