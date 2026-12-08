"""
@file     apps/admin_api/middleware/no_store_middleware.py
@module   Platform security
@description
  NoStoreMiddleware add /admin/v1/employees* to the sensitive route list.
  In plain words: NoStoreMiddleware add /admin/v1/employees* to the sensitive route list. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-02
@lld-file docs/modules/TEN/lld/EPIC-TEN-02/LLD-EPIC-TEN-02-employee-list-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-02/pseudo-code/apps/admin_api/middleware/no_store_middleware.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN02-001
@subtask  ST-TEN02-001-BE-06
@contract C-TEN02-01
"""

class NoStoreMiddleware:
    """
    @class NoStoreMiddleware
    @story US-TEN02-001
    @subtask ST-TEN02-001-BE-06
    @contract C-TEN02-01
    @owasp A02 AC-SEC-TEN-09-05
    In plain words: NoStoreMiddleware add /admin/v1/employees* to the sensitive route list.
    @dependencies none
    Class RTM: US-TEN02-001 | ST-TEN02-001-BE-06 | C-TEN02-01 | A02 AC-SEC-TEN-09-05
    """

    def run(self):
        """
        @method NoStoreMiddleware.run
        @story US-TEN02-001
        """
        # TODO: Replies with personal data carry no-store headers
        raise NotImplementedError

