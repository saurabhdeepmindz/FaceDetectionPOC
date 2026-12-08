"""
@file     libs/common/ports/outside_system_port.py
@module   Configuration and delivery
@description
  The one door to an outside system (e-mail service, key service, infrared hook).
  In plain words: every call to a system outside the server goes through this door, so one wrapper can
  limit its time, retries and load.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/ports/outside_system_port.py
@lld-synced v0.1
@status   built
@story    US-SEC01-027
@subtask  ST-SEC01-027-BE-03
"""
from abc import ABC, abstractmethod


class OutsideSystemPort(ABC):
    """
    @class OutsideSystemPort
    @story US-SEC01-027
    @subtask ST-SEC01-027-BE-03
    In plain words: the contract an adapter for an outside system fulfils.
    @dependencies none
    Class RTM: US-SEC01-027 | ST-SEC01-027-BE-03 | no contract
    """

    @abstractmethod
    def invoke(self, request):
        """
        @method OutsideSystemPort.invoke
        @story US-SEC01-027
        Sends one request to the outside system and returns its answer; may raise on failure or timeout.
        """
