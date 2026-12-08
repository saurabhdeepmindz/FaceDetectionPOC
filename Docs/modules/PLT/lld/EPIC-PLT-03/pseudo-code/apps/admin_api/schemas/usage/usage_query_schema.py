"""
@file     apps/admin_api/schemas/usage/usage_query_schema.py
@module   Session and credentials
@description
  Platform administrator: usage per tenant for a period, by outcome.
  In plain words: Platform administrator: usage per tenant for a period, by outcome. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@lld-file docs/modules/PLT/lld/EPIC-PLT-03/LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-03/pseudo-code/apps/admin_api/schemas/usage/usage_query_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT03-003
@subtask  ST-PLT03-003-BE-06
@contract C-PLT03-01
"""

class UsageQuerySchema:
    """
    @class UsageQuerySchema
    @story US-PLT03-003
    @subtask ST-PLT03-003-BE-06
    @contract C-PLT03-01
    @owasp A03 AC-SEC-PLT-07-02
    In plain words: Platform administrator: usage per tenant for a period, by outcome.
    @dependencies none
    Class RTM: US-PLT03-003 | ST-PLT03-003-BE-06 | C-PLT03-01 | A03 AC-SEC-PLT-07-02
    """

    def validate_filters(self):
        """
        @method UsageQuerySchema.validate_filters
        @story US-PLT03-003
        """
        # TODO: Wrong date, start after end, tenant not on the list, quote characters: refused naming the field; no query altered
        raise NotImplementedError

