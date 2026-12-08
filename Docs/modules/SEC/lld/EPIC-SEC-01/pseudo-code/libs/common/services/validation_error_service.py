"""
@file     libs/common/services/validation_error_service.py
@module   Input handling
@description
  names the field and rule, never echoes the value.
  In plain words: names the field and rule, never echoes the value. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/validation_error_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-005
@subtask  ST-SEC01-005-BE-04
@contract C-SEC01-01
"""

class ValidationErrorService:
    """
    @class ValidationErrorService
    @story US-SEC01-005
    @subtask ST-SEC01-005-BE-04
    @contract C-SEC01-01
    @owasp A03 AC-SEC-PLT-12
    In plain words: names the field and rule, never echoes the value.
    @dependencies InvalidRequestException
    Class RTM: US-SEC01-005 | ST-SEC01-005-BE-04 | C-SEC01-01 | A03 AC-SEC-PLT-12
    """

    def to_field_issues(self, errors):
        """
        @method ValidationErrorService.to_field_issues
        @story US-SEC01-005
        """
        # TODO: step 1: Turn each pydantic error into field name plus rule name; the submitted value is never echoed
        # TODO: step 2: Raise `InvalidRequestException` (400, `INVALID_REQUEST`); nothing is saved because no service ran (uses `InvalidRequestException`)
        raise NotImplementedError

