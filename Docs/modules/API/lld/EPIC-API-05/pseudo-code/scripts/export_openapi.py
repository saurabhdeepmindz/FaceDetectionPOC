"""
@file     scripts/export_openapi.py
@module   Platform security
@description
  Versioned paths and the OpenAPI file generated from code.
  In plain words: Versioned paths and the OpenAPI file generated from code. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-05/pseudo-code/scripts/export_openapi.py
@lld-synced v0.1
@status   pseudo
@story    US-API05-009
@subtask  ST-API05-009-BE-01
@contract C-API05-09
"""

class OpenApiExporter:
    """
    @class OpenApiExporter
    @story US-API05-009
    @subtask ST-API05-009-BE-01
    @contract C-API05-09
    In plain words: Versioned paths and the OpenAPI file generated from code.
    @dependencies create_app
    Class RTM: US-API05-009 | ST-API05-009-BE-01 | C-API05-09
    """

    def export(self):
        """
        @method OpenApiExporter.export
        @story US-API05-009
        """
        # TODO: step 1: Build the app with `create_app` (test profile) and dump `app.openapi()` as sorted JSON. (uses `create_app`)
        # TODO: step 2: Write to `docs/openapi/openapi.json`. (uses `create_app`)
        raise NotImplementedError

    def compare(self):
        """
        @method OpenApiExporter.compare
        @story US-API05-009
        """
        # TODO: step 1: Export to a temporary file and compare with the committed file. (uses `OpenApiExporter.export`)
        # TODO: step 2: Any difference fails `make check` with the changed paths listed (AC-API-05-15). Also checks that every path of FR-031.1 and Annex D.3 is present under `/v1` (AC-API-05-01). (uses `OpenApiExporter.export`)
        raise NotImplementedError

