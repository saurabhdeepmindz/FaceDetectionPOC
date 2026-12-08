"""
@file     apps/admin_api/schemas/tenants/limits_save_schema.py
@module   Input handling
@description
  Platform administrator saves limits and switches together.
  In plain words: Platform administrator saves limits and switches together. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@lld-file docs/modules/PLT/lld/EPIC-PLT-02/LLD-EPIC-PLT-02-limits-and-features-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-02/pseudo-code/apps/admin_api/schemas/tenants/limits_save_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT02-003
@subtask  ST-PLT02-003-BE-02
@contract C-PLT02-03
"""

class LimitsSaveSchema:
    """
    @class LimitsSaveSchema
    @story US-PLT02-003
    @subtask ST-PLT02-003-BE-02
    @contract C-PLT02-03
    @owasp A03 AC-SEC-PLT-06-02
    In plain words: Platform administrator saves limits and switches together.
    @dependencies none
    Class RTM: US-PLT02-003 | ST-PLT02-003-BE-02 | C-PLT02-03 | A03 AC-SEC-PLT-06-02
    """

    def validate_numbers(self):
        """
        @method LimitsSaveSchema.validate_numbers
        @story US-PLT02-003
        """
        # TODO: Every limit, allowance and switch is checked for type and range on the server; the field is named; nothing is saved
        raise NotImplementedError

    def validate_features(self):
        """
        @method LimitsSaveSchema.validate_features
        @story US-PLT02-003
        """
        # TODO: Every limit, allowance and switch is checked for type and range on the server; the field is named; nothing is saved
        raise NotImplementedError

