"""
@file     apps/admin_api/schemas/usage/usage_query_schema.py
@module   Access control
@description
  drop_unknown [security].
  In plain words: drop_unknown [security]. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-08
@lld-file docs/modules/TEN/lld/EPIC-TEN-08/LLD-EPIC-TEN-08-tenant-usage-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-08/pseudo-code/apps/admin_api/schemas/usage/usage_query_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN08-001
@subtask  ST-TEN08-001-BE-04
@contract C-TEN08-01
"""

class UsageQuerySchema:
    """
    @class UsageQuerySchema
    @story US-TEN08-001
    @subtask ST-TEN08-001-BE-04
    @contract C-TEN08-01
    @owasp A03 AC-SEC-TEN-15-05
    In plain words: drop_unknown [security].
    @dependencies none
    Class RTM: US-TEN08-001 | ST-TEN08-001-BE-04 | C-TEN08-01 | A03 AC-SEC-TEN-15-05
    """

    def check_month(self):
        """
        @method UsageQuerySchema.check_month
        @story US-TEN08-001
        """
        # TODO: Period is checked for type, real date, order and span; the error names the field
        raise NotImplementedError

    def check_range(self):
        """
        @method UsageQuerySchema.check_range
        @story US-TEN08-001
        """
        # TODO: Period is checked for type, real date, order and span; the error names the field
        raise NotImplementedError

