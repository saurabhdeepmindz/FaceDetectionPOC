"""
@file     apps/admin_api/dependencies/usage_dependency.py
@module   Session and credentials
@description
  Platform administrator: usage per tenant for a period, by outcome.
  In plain words: Platform administrator: usage per tenant for a period, by outcome. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@lld-file docs/modules/PLT/lld/EPIC-PLT-03/LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-03/pseudo-code/apps/admin_api/dependencies/usage_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT03-003
@subtask  ST-PLT03-003-BE-10
@contract C-PLT03-01
"""

class usage_dependency:
    """
    @class usage_dependency
    @story US-PLT03-003
    @subtask ST-PLT03-003-BE-10
    @contract C-PLT03-01
    In plain words: Platform administrator: usage per tenant for a period, by outcome.
    @dependencies none
    Class RTM: US-PLT03-003 | ST-PLT03-003-BE-10 | C-PLT03-01
    """

    def get_usage_report_service(self):
        """
        @method usage_dependency.get_usage_report_service
        @story US-PLT03-003
        """
        # TODO: steps of usage_dependency.get_usage_report_service as the LLD slice describes them
        raise NotImplementedError

    def get_overview_service(self):
        """
        @method usage_dependency.get_overview_service
        @story US-PLT03-003
        """
        # TODO: steps of usage_dependency.get_overview_service as the LLD slice describes them
        raise NotImplementedError

    def get_export_service(self):
        """
        @method usage_dependency.get_export_service
        @story US-PLT03-003
        """
        # TODO: steps of usage_dependency.get_export_service as the LLD slice describes them
        raise NotImplementedError

