"""
@file     apps/control_panel/commands/preflight_command.py
@module   Front-end shared pieces
@description
  run. Reads cores; disk flags; calls the service; prints the result.
  In plain words: run. Reads cores; disk flags; calls the service; prints the result. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/apps/control_panel/commands/preflight_command.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-008
@subtask  ST-API08-008-BE-07
"""

class PreflightCommand:
    """
    @class PreflightCommand
    @story US-API08-008
    @subtask ST-API08-008-BE-07
    In plain words: run. Reads cores; disk flags; calls the service; prints the result.
    @dependencies none
    Class RTM: US-API08-008 | ST-API08-008-BE-07 | no contract
    """

    def memory(self):
        """
        @method PreflightCommand.memory
        @story US-API08-008
        """
        # TODO: steps of PreflightCommand.memory as the LLD slice describes them
        raise NotImplementedError

    def ports(self):
        """
        @method PreflightCommand.ports
        @story US-API08-008
        """
        # TODO: steps of PreflightCommand.ports as the LLD slice describes them
        raise NotImplementedError

