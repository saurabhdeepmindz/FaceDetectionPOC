"""
@file     libs/common/models/strict_request_model.py
@module   Input handling
@description
  Input handling: every field is checked by a request schema.
  In plain words: Input handling: every field is checked by a request schema. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/models/strict_request_model.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-005
@subtask  ST-SEC01-005-BE-01
"""

class StrictRequestModel:
    """
    @class StrictRequestModel
    @story US-SEC01-005
    @subtask ST-SEC01-005-BE-01
    In plain words: Input handling: every field is checked by a request schema.
    @dependencies none
    Class RTM: US-SEC01-005 | ST-SEC01-005-BE-01 | no contract
    """

    def reject_control_characters(self, value):
        """
        @method StrictRequestModel.reject_control_characters
        @story US-SEC01-005
        """
        # TODO: steps of StrictRequestModel.reject_control_characters as the LLD slice describes them
        raise NotImplementedError

