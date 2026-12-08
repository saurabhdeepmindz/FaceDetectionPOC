"""
@file     apps/admin_api/middleware/body_size_middleware.py
@module   Platform security
@description
  BodySizeMiddleware per-route limits (single enrol about 16 MB as base64; bulk 50 MB) read from UploadLimits; 413 above.
  In plain words: BodySizeMiddleware per-route limits (single enrol about 16 MB as base64; bulk 50 MB) read from UploadLimits; 413 above. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@lld-file docs/modules/TEN/lld/EPIC-TEN-03/LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-03/pseudo-code/apps/admin_api/middleware/body_size_middleware.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN03-001
@subtask  ST-TEN03-001-BE-11
@contract C-TEN03-01
"""

class BodySizeMiddleware:
    """
    @class BodySizeMiddleware
    @story US-TEN03-001
    @subtask ST-TEN03-001-BE-11
    @contract C-TEN03-01
    In plain words: BodySizeMiddleware per-route limits (single enrol about 16 MB as base64; bulk 50 MB) read from UploadLimits; 413 above.
    @dependencies none
    Class RTM: US-TEN03-001 | ST-TEN03-001-BE-11 | C-TEN03-01
    """

    def run(self):
        """
        @method BodySizeMiddleware.run
        @story US-TEN03-001
        """
        # TODO: steps of BodySizeMiddleware.run as the LLD slice describes them
        raise NotImplementedError

