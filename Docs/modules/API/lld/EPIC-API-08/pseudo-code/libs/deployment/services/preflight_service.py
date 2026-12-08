"""
@file     libs/deployment/services/preflight_service.py
@module   Front-end shared pieces
@description
  _ports_free. Pure function of host facts passed in; the command collects the facts.
  In plain words: _ports_free. Pure function of host facts passed in; the command collects the facts. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/libs/deployment/services/preflight_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-008
@subtask  ST-API08-008-BE-06
"""

class PreflightService:
    """
    @class PreflightService
    @story US-API08-008
    @subtask ST-API08-008-BE-06
    @owasp A02 AC-SEC-API-08-12
    In plain words: _ports_free. Pure function of host facts passed in; the command collects the facts.
    @dependencies none
    Class RTM: US-API08-008 | ST-API08-008-BE-06 | no contract | A02 AC-SEC-API-08-12
    """

    def check(self):
        """
        @method PreflightService.check
        @story US-API08-008
        """
        # TODO: On-premise database disk and backups are encrypted; the guide says who sets it up
        raise NotImplementedError

    def _cores_and_memory(self):
        """
        @method PreflightService._cores_and_memory
        @story US-API08-008
        """
        # TODO: On-premise database disk and backups are encrypted; the guide says who sets it up
        raise NotImplementedError

    def _disk_encryption_on(self):
        """
        @method PreflightService._disk_encryption_on
        @story US-API08-008
        """
        # TODO: On-premise database disk and backups are encrypted; the guide says who sets it up
        raise NotImplementedError

