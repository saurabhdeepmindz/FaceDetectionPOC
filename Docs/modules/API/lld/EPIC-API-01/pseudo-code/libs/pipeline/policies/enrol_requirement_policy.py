"""
@file     libs/pipeline/policies/enrol_requirement_policy.py
@module   Input handling
@description
  Integrator developer is stopped from enrolling a photo of a photo or a phone screen.
  In plain words: Integrator developer is stopped from enrolling a photo of a photo or a phone screen. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/policies/enrol_requirement_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API01-003
@subtask  ST-API01-003-BE-05
@contract C-API01-01
"""

class EnrolRequirementPolicy:
    """
    @class EnrolRequirementPolicy
    @story US-API01-003
    @subtask ST-API01-003-BE-05
    @contract C-API01-01
    @owasp A01 AC-SEC-API-01-14
    @owasp A04 AC-SEC-API-01-14
    In plain words: Integrator developer is stopped from enrolling a photo of a photo or a phone screen.
    @dependencies none
    Class RTM: US-API01-003 | ST-API01-003-BE-05 | C-API01-01 | A01 AC-SEC-API-01-14; A04 AC-SEC-API-01-14
    """

    def effective(self):
        """
        @method EnrolRequirementPolicy.effective
        @story US-API01-003
        """
        # TODO: step 1: Read the tenant policy: live-person on or off and the minimum number of photos. (uses PolicyReaderPort.read)
        # TODO: step 2: Take the caller's require_liveness. The result is on when the tenant says on, or when the caller says on. (uses EnrolRequirementPolicy.effective)
        # TODO: step 3: A caller that sends fewer photos than the tenant minimum is refused with 400 naming frames; nothing loosens a check. (uses EnrolRequirementPolicy.effective)
        raise NotImplementedError

