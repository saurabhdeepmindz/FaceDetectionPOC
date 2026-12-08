"""
@file     apps/admin_api/middleware/no_store_middleware.py
@module   Platform security
@description
  NoStoreMiddleware add /admin/v1/jobs* to the sensitive route list (employees* added by EPIC-TEN-02).
  In plain words: NoStoreMiddleware add /admin/v1/jobs* to the sensitive route list (employees* added by EPIC-TEN-02). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@lld-file docs/modules/TEN/lld/EPIC-TEN-03/LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-03/pseudo-code/apps/admin_api/middleware/no_store_middleware.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN03-001
@subtask  ST-TEN03-001-BE-10
@contract C-TEN03-04
"""

class NoStoreMiddleware:
    """
    @class NoStoreMiddleware
    @story US-TEN03-001
    @subtask ST-TEN03-001-BE-10
    @contract C-TEN03-04
    In plain words: NoStoreMiddleware add /admin/v1/jobs* to the sensitive route list (employees* added by EPIC-TEN-02).
    @dependencies none
    Class RTM: US-TEN03-001 | ST-TEN03-001-BE-10 | C-TEN03-04
    """

    def run(self):
        """
        @method NoStoreMiddleware.run
        @story US-TEN03-001
        """
        # TODO: steps of NoStoreMiddleware.run as the LLD slice describes them
        raise NotImplementedError

