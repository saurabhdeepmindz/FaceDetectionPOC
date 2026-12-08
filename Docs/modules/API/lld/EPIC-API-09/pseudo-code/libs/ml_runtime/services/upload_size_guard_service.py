"""
@file     libs/ml_runtime/services/upload_size_guard_service.py
@module   Access control
@description
  UploadSizeGuard check_image. Image over 12 MB gives PayloadTooLargeException; then calls the downscale.
  In plain words: UploadSizeGuard check_image. Image over 12 MB gives PayloadTooLargeException; then calls the downscale. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/libs/ml_runtime/services/upload_size_guard_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-001
@subtask  ST-API09-001-BE-03
@contract C-API09-01
"""

class UploadSizeGuard:
    """
    @class UploadSizeGuard
    @story US-API09-001
    @subtask ST-API09-001-BE-03
    @contract C-API09-01
    In plain words: UploadSizeGuard check_image. Image over 12 MB gives PayloadTooLargeException; then calls the downscale.
    @dependencies none
    Class RTM: US-API09-001 | ST-API09-001-BE-03 | C-API09-01
    """

    def run(self):
        """
        @method UploadSizeGuard.run
        @story US-API09-001
        """
        # TODO: steps of UploadSizeGuard.run as the LLD slice describes them
        raise NotImplementedError

