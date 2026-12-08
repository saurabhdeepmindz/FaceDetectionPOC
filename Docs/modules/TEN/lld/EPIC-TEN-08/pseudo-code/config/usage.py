"""
@file     config/usage.py
@module   Access control
@description
  Read the tenant's usage: meter figures and checks per day.
  In plain words: Read the tenant's usage: meter figures and checks per day. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-08
@lld-file docs/modules/TEN/lld/EPIC-TEN-08/LLD-EPIC-TEN-08-tenant-usage-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-08/pseudo-code/config/usage.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN08-001
@subtask  ST-TEN08-001-BE-19
@contract C-TEN08-01
"""

class UsageSettings:
    """
    @class UsageSettings
    @story US-TEN08-001
    @subtask ST-TEN08-001-BE-19
    @contract C-TEN08-01
    In plain words: Read the tenant's usage: meter figures and checks per day.
    @dependencies none
    Class RTM: US-TEN08-001 | ST-TEN08-001-BE-19 | C-TEN08-01
    """

    def day_retention_months(self):
        """
        @method UsageSettings.day_retention_months
        @story US-TEN08-001
        """
        # TODO: steps of UsageSettings.day_retention_months as the LLD slice describes them
        raise NotImplementedError

    def export_per_minute(self):
        """
        @method UsageSettings.export_per_minute
        @story US-TEN08-001
        """
        # TODO: steps of UsageSettings.export_per_minute as the LLD slice describes them
        raise NotImplementedError

    def max_export_days(self):
        """
        @method UsageSettings.max_export_days
        @story US-TEN08-001
        """
        # TODO: steps of UsageSettings.max_export_days as the LLD slice describes them
        raise NotImplementedError

