"""
@file     scripts/gate_image_provenance.py
@module   Configuration and delivery
@description
  release image carries the pipeline build id and the reviewed commit.
  In plain words: release image carries the pipeline build id and the reviewed commit. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/gate_image_provenance.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-024
@subtask  ST-SEC01-024-BE-03
"""

class ImageProvenanceGate:
    """
    @class ImageProvenanceGate
    @story US-SEC01-024
    @subtask ST-SEC01-024-BE-03
    @owasp A08 AC-SEC-PLT-43
    In plain words: release image carries the pipeline build id and the reviewed commit.
    @dependencies none
    Class RTM: US-SEC01-024 | ST-SEC01-024-BE-03 | no contract | A08 AC-SEC-PLT-43
    """

    def verify(self, image_labels):
        """
        @method ImageProvenanceGate.verify
        @story US-SEC01-024
        """
        # TODO: step 1: The release image carries the pipeline build id and the reviewed commit; an image without them is not released (uses image labels)
        raise NotImplementedError

