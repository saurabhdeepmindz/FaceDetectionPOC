"""
@file     config/app.py
@module   Configuration and delivery
@description
  docs_enabled. deployment_mode is cloud or onprem.
  In plain words: docs_enabled. deployment_mode is cloud or onprem. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/config/app.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-005
@subtask  ST-API08-005-BE-01
@contract C-API08-05
"""

class AppSettings:
    """
    @class AppSettings
    @story US-API08-005
    @subtask ST-API08-005-BE-01
    @contract C-API08-05
    In plain words: docs_enabled. deployment_mode is cloud or onprem.
    @dependencies none
    Class RTM: US-API08-005 | ST-API08-005-BE-01 | C-API08-05
    """

    def environment(self):
        """
        @method AppSettings.environment
        @story US-API08-005
        """
        # TODO: steps of AppSettings.environment as the LLD slice describes them
        raise NotImplementedError

    def deployment_mode(self):
        """
        @method AppSettings.deployment_mode
        @story US-API08-005
        """
        # TODO: steps of AppSettings.deployment_mode as the LLD slice describes them
        raise NotImplementedError

