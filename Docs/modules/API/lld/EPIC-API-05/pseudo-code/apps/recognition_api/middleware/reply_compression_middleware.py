"""
@file     apps/recognition_api/middleware/reply_compression_middleware.py
@module   Audit and logging
@description
  Body size, gzip and safe header values.
  In plain words: Body size, gzip and safe header values. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-05/pseudo-code/apps/recognition_api/middleware/reply_compression_middleware.py
@lld-synced v0.1
@status   pseudo
@story    US-API05-004
@subtask  ST-API05-004-BE-05
@contract C-API05-04
"""

class ReplyCompressionMiddleware:
    """
    @class ReplyCompressionMiddleware
    @story US-API05-004
    @subtask ST-API05-004-BE-05
    @contract C-API05-04
    In plain words: Body size, gzip and safe header values.
    @dependencies none
    Class RTM: US-API05-004 | ST-API05-004-BE-05 | C-API05-04
    """

    def dispatch(self):
        """
        @method ReplyCompressionMiddleware.dispatch
        @story US-API05-004
        """
        # TODO: step 1: If the caller sends `Accept-Encoding: gzip`, compress a reply above a small size (suggested 1 KB). Request bodies are accepted gzip-compressed in any case (AC-API-05-10; Appendix B 8).
        # TODO: step 2: Never compress a reply that carries a key secret in a way that changes its headers (the no-store header is kept).
        raise NotImplementedError

