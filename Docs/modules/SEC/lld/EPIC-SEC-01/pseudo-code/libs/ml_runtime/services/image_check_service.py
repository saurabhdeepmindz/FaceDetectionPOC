"""
@file     libs/ml_runtime/services/image_check_service.py
@module   Input handling
@description
  returns ; private.
  In plain words: returns ; private. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/ml_runtime/services/image_check_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-008
@subtask  ST-SEC01-008-BE-02
"""

class ImageCheckService:
    """
    @class ImageCheckService
    @story US-SEC01-008
    @subtask ST-SEC01-008-BE-02
    @owasp A03 AC-SEC-PLT-15
    @owasp A08 AC-SEC-PLT-15
    In plain words: returns ; private.
    @dependencies InvalidImageException, PayloadTooLargeException, cv2, ml_runtime
    Class RTM: US-SEC01-008 | ST-SEC01-008-BE-02 | no contract | A03 AC-SEC-PLT-15; A08 AC-SEC-PLT-15
    """

    def check(self, data, declared_name):
        """
        @method ImageCheckService.check
        @story US-SEC01-008
        """
        # TODO: step 1: Read the type from the first bytes (JPEG, PNG, WebP), not from the name or the content type
        # TODO: step 2: Refuse above 12 MB with `PAYLOAD_TOO_LARGE` (413); refuse an unsafe `declared_name` (not `^[A-Za-z0-9._-]{1,100}$`) (uses `PayloadTooLargeException`)
        # TODO: step 3: Read the header size first and refuse above the pixel cap (decompression-bomb guard) (uses `cv2` inside `ml_runtime` only (rule B16))
        # TODO: step 4: Decode in memory; a damaged image gives `INVALID_IMAGE`; nothing is written to disk (uses `InvalidImageException`)
        raise NotImplementedError

