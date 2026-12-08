"""
@file     apps/recognition_api/middleware/body_size_middleware.py
@module   Audit and logging
@description
  Body size, gzip and safe header values.
  In plain words: Body size, gzip and safe header values. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-05/pseudo-code/apps/recognition_api/middleware/body_size_middleware.py
@lld-synced v0.1
@status   pseudo
@story    US-API05-004
@subtask  ST-API05-004-BE-02
@contract C-API05-04
"""

class BodySizeMiddleware:
    """
    @class BodySizeMiddleware
    @story US-API05-004
    @subtask ST-API05-004-BE-02
    @contract C-API05-04
    @owasp A03 AC-SEC-API-05-06
    In plain words: Body size, gzip and safe header values.
    @dependencies GzipBodyUtil.read_limited, PayloadTooLargeException
    Class RTM: US-API05-004 | ST-API05-004-BE-02 | C-API05-04 | A03 AC-SEC-API-05-06
    """

    def dispatch(self):
        """
        @method BodySizeMiddleware.dispatch
        @story US-API05-004
        """
        # TODO: step 1: Refuse at once when `Content-Length` is above the cap of the route (50 MB general; a smaller cap for inspect-frame, set in `ApiContractSettings`): 413 `PayloadTooLargeException`. (uses `GzipBodyUtil.read_limited`, `PayloadTooLargeException`)
        # TODO: step 2: If `Content-Encoding` is gzip, hand the stream to `GzipBodyUtil.read_limited`. (uses `GzipBodyUtil.read_limited`, `PayloadTooLargeException`)
        # TODO: step 3: Control (A03, AC-SEC-API-05-06): an image above the longest-side cap is refused with `INVALID_IMAGE` by the image check; the body is never read whole into work memory first. (uses `GzipBodyUtil.read_limited`, `PayloadTooLargeException`)
        raise NotImplementedError

