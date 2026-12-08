"""
@file     apps/recognition_api/schemas/faces/photo_inputs_schema.py
@module   Session and credentials
@description
  Photo inputs: frames, single image, infrared image and the tier that ran.
  In plain words: Photo inputs: frames, single image, infrared image and the tier that ran. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-05/pseudo-code/apps/recognition_api/schemas/faces/photo_inputs_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-API05-003
@subtask  ST-API05-003-BE-02
@contract C-API05-03
"""

class PhotoInputsSchema:
    """
    @class PhotoInputsSchema
    @story US-API05-003
    @subtask ST-API05-003-BE-02
    @contract C-API05-03
    @owasp A03 AC-SEC-API-05-07
    @owasp A10 AC-SEC-API-05-08
    In plain words: Photo inputs: frames, single image, infrared image and the tier that ran.
    @dependencies LivenessTier
    Class RTM: US-API05-003 | ST-API05-003-BE-02 | C-API05-03 | A03 AC-SEC-API-05-07; A10 AC-SEC-API-05-08
    """

    def check_counts(self):
        """
        @method PhotoInputsSchema.check_counts
        @story US-API05-003
        """
        # TODO: step 1: Count `frames`: 2 to 5 images; 1 or 6 or more is refused with 400 naming the field. Control (A03, AC-SEC-API-05-07, AC-API-05-21). (uses image check (EPIC-SEC-01))
        # TODO: step 2: Each image must be base64 text; the type (JPEG, PNG, WebP) is read from the content by the platform image check, not from a name. (uses image check (EPIC-SEC-01))
        raise NotImplementedError

    def reject_links(self):
        """
        @method PhotoInputsSchema.reject_links
        @story US-API05-003
        """
        # TODO: step 1: Control (A10, AC-SEC-API-05-08): a value that starts with a scheme (`http`, `https`, `ftp`, `file`, `data:` with a host) or is not base64 is refused with `INVALID_IMAGE`. The class imports no HTTP client; a static test proves it. No connection is ever opened for an image.
        raise NotImplementedError

    def select_tier(self):
        """
        @method PhotoInputsSchema.select_tier
        @story US-API05-003
        """
        # TODO: step 1: `frames` present: tier 2 (burst). `image` only: tier 1 (single, weaker). `ir_image` present as well: tier 3 is added. All three present: the strongest tier the input allows runs (edge case 9d). (uses `LivenessTier`)
        # TODO: step 2: Return the tier as `LivenessTier`; the owner epic adds it to the reply (AC-API-05-03 to -05). (uses `LivenessTier`)
        raise NotImplementedError

