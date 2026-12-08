"""
@file     libs/common/services/ist_day_service.py
@module   Access control
@description
  Read the tenant's usage: meter figures and checks per day.
  In plain words: Read the tenant's usage: meter figures and checks per day. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-08
@lld-file docs/modules/TEN/lld/EPIC-TEN-08/LLD-EPIC-TEN-08-tenant-usage-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-08/pseudo-code/libs/common/services/ist_day_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN08-001
@subtask  ST-TEN08-001-BE-18
@contract C-TEN08-01
"""

class IstDayService:
    """
    @class IstDayService
    @story US-TEN08-001
    @subtask ST-TEN08-001-BE-18
    @contract C-TEN08-01
    In plain words: Read the tenant's usage: meter figures and checks per day.
    @dependencies none
    Class RTM: US-TEN08-001 | ST-TEN08-001-BE-18 | C-TEN08-01
    """

    def today(self):
        """
        @method IstDayService.today
        @story US-TEN08-001
        """
        # TODO: steps of IstDayService.today as the LLD slice describes them
        raise NotImplementedError

    def day_of(self):
        """
        @method IstDayService.day_of
        @story US-TEN08-001
        """
        # TODO: steps of IstDayService.day_of as the LLD slice describes them
        raise NotImplementedError

    def first_day_of_month(self):
        """
        @method IstDayService.first_day_of_month
        @story US-TEN08-001
        """
        # TODO: steps of IstDayService.first_day_of_month as the LLD slice describes them
        raise NotImplementedError

