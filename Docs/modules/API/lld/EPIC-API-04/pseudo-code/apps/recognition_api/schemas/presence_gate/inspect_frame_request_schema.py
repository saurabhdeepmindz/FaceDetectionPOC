"""
@file     apps/recognition_api/schemas/presence_gate/inspect_frame_request_schema.py
@module   Configuration and delivery
@description
  Inspect-frame guidance call.
  In plain words: Inspect-frame guidance call. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/apps/recognition_api/schemas/presence_gate/inspect_frame_request_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-API04-005
@subtask  ST-API04-005-BE-03
@contract C-API04-05
"""

class InspectFrameRequestSchema:
    """
    @class InspectFrameRequestSchema
    @story US-API04-005
    @subtask ST-API04-005-BE-03
    @contract C-API04-05
    @owasp A03 AC-SEC-API-04-05
    In plain words: Inspect-frame guidance call.
    @dependencies none
    Class RTM: US-API04-005 | ST-API04-005-BE-03 | C-API04-05 | A03 AC-SEC-API-04-05
    """

    def check_image(self):
        """
        @method InspectFrameRequestSchema.check_image
        @story US-API04-005
        """
        # TODO: step 1: Control (A03, AC-SEC-API-04-05): the value must be base64; the type is read from the content (JPEG, PNG or WebP), not from a name; unreadable or oversize gives `INVALID_IMAGE` (400). (uses image check (EPIC-SEC-01))
        # TODO: step 2: Reuse the platform image check; add no second decoder. (uses image check (EPIC-SEC-01))
        # TODO: step 3: Unknown fields, including any tenant or group name, are dropped and never read (AC-SEC-API-04-02). (uses image check (EPIC-SEC-01))
        raise NotImplementedError

    def check_mode(self):
        """
        @method InspectFrameRequestSchema.check_mode
        @story US-API04-005
        """
        # TODO: step 1: Control (A03): `mode` must be exactly `verify` or `enroll`; anything else gives 400 `INVALID_IMAGE` naming the field.
        raise NotImplementedError

