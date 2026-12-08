"""
@file     apps/recognition_api/middleware/body_size_middleware.py
@module   Access control
@description
  _read_with_cap. Stops reading a gzip body at the decompressed limit (suggested, AC-SEC-API-09-09); body over 50 MB compressed gives 413 with nothing processed.
  In plain words: _read_with_cap. Stops reading a gzip body at the decompressed limit (suggested, AC-SEC-API-09-09); body over 50 MB compressed gives 413 with nothing processed. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/apps/recognition_api/middleware/body_size_middleware.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-001
@subtask  ST-API09-001-BE-01
@contract C-API09-01
"""

class BodySizeMiddleware:
    """
    @class BodySizeMiddleware
    @story US-API09-001
    @subtask ST-API09-001-BE-01
    @contract C-API09-01
    @owasp A04 AC-SEC-API-09-09
    In plain words: _read_with_cap. Stops reading a gzip body at the decompressed limit (suggested, AC-SEC-API-09-09); body over 50 MB compressed gives 413 with nothing processed.
    @dependencies none
    Class RTM: US-API09-001 | ST-API09-001-BE-01 | C-API09-01 | A04 AC-SEC-API-09-09
    """

    def dispatch(self):
        """
        @method BodySizeMiddleware.dispatch
        @story US-API09-001
        """
        # TODO: step 1: Read `Content-Length`; over the 50 MB limit gives 413 at once (control A04). (uses LimitSettings (EPIC-API-08))
        # TODO: step 2: `_read_with_cap`: stream the body; for a gzip body count decompressed bytes and stop at the decompressed limit (control A04, blue). (uses gzip stream)
        # TODO: step 3: Hand the body to the route; images pass `UploadSizeGuard.check_image` later in the pipeline. (uses UploadSizeGuard.check_image)
        # TODO: step 4: Every refusal is the standard failure body without stack, path or library name (control A05). (uses ErrorPresenter.present (EPIC-SEC-01))
        raise NotImplementedError

