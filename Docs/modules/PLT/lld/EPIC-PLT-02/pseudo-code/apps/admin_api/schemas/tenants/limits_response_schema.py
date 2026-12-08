"""
@file     apps/admin_api/schemas/tenants/limits_response_schema.py
@module   Access control
@description
  Platform user reads the limits and capabilities of a tenant.
  In plain words: Platform user reads the limits and capabilities of a tenant. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@lld-file docs/modules/PLT/lld/EPIC-PLT-02/LLD-EPIC-PLT-02-limits-and-features-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-02/pseudo-code/apps/admin_api/schemas/tenants/limits_response_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT02-001
@subtask  ST-PLT02-001-BE-02
@contract C-PLT02-01
"""

class LimitsResponseSchema:
    """
    @class LimitsResponseSchema
    @story US-PLT02-001
    @subtask ST-PLT02-001-BE-02
    @contract C-PLT02-01
    In plain words: Platform user reads the limits and capabilities of a tenant.
    @dependencies none
    Class RTM: US-PLT02-001 | ST-PLT02-001-BE-02 | C-PLT02-01
    """

    def model_validate(self):
        """
        @method LimitsResponseSchema.model_validate
        @story US-PLT02-001
        """
        # TODO: steps of LimitsResponseSchema.model_validate as the LLD slice describes them
        raise NotImplementedError

