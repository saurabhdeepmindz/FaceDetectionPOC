"""
@file     libs/common/models/error_body_model.py
@module   Error handling
@description
  maps unknown errors to a generic body.
  In plain words: maps unknown errors to a generic body. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/models/error_body_model.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-026
@subtask  ST-SEC01-026-BE-03
@contract C-SEC01-01
"""

class ErrorBodyModel:
    """
    @class ErrorBodyModel
    @story US-SEC01-026
    @subtask ST-SEC01-026-BE-03
    @contract C-SEC01-01
    In plain words: maps unknown errors to a generic body.
    @dependencies none
    Class RTM: US-SEC01-026 | ST-SEC01-026-BE-03 | C-SEC01-01
    """

    def build(self, exc, request_id):
        """
        @method ErrorBodyModel.build
        @story US-SEC01-026
        """
        # TODO: steps of ErrorBodyModel.build as the LLD slice describes them
        raise NotImplementedError

