"""
@file     libs/pipeline/ports/policy_reader_port.py
@module   Platform security
@description
  TenantCheckPolicy threshold, min_threshold, presence_check_on, liveness_check_on, min_photos, standalone_liveness_on, infrared_on, weaker_tier_allowed, candidates_to_device.
  In plain words: TenantCheckPolicy threshold, min_threshold, presence_check_on, liveness_check_on, min_photos, standalone_liveness_on, infrared_on, weaker_tier_allowed, candidates_to_device. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/ports/policy_reader_port.py
@lld-synced v0.1
@status   pseudo
@story    US-API01-003
@subtask  ST-API01-003-BE-03
"""

class PolicyReaderPort:
    """
    @class PolicyReaderPort
    @story US-API01-003
    @subtask ST-API01-003-BE-03
    In plain words: part of TenantCheckPolicy threshold, min_threshold, presence_check_on, liveness_check_on, min_photos, standalone_liveness_on, infrared_on, weaker_tier_allowed, candidates_to_device.
    @dependencies none
    Class RTM: US-API01-003 | ST-API01-003-BE-03 | no contract
    """

    def read(self):
        """
        @method PolicyReaderPort.read
        @story US-API01-003
        """
        # TODO: steps of PolicyReaderPort.read as the LLD slice describes them
        raise NotImplementedError

class TenantCheckPolicy:
    """
    @class TenantCheckPolicy
    @story US-API01-003
    @subtask ST-API01-003-BE-03
    In plain words: part of TenantCheckPolicy threshold, min_threshold, presence_check_on, liveness_check_on, min_photos, standalone_liveness_on, infrared_on, weaker_tier_allowed, candidates_to_device.
    @dependencies none
    Class RTM: US-API01-003 | ST-API01-003-BE-03 | no contract
    """

    def run(self):
        """
        @method TenantCheckPolicy.run
        @story US-API01-003
        """
        # TODO: steps of TenantCheckPolicy.run as the LLD slice describes them
        raise NotImplementedError

