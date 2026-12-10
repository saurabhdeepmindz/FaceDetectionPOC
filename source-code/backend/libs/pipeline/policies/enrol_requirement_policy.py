"""
@file     libs/pipeline/policies/enrol_requirement_policy.py
@module   Device API: capture stage
@description
  Decides whether the live-person check runs for an enrolment: on when the tenant says on or the caller says on; never off by the caller. Too few photos is refused.
  In plain words: a caller can make the checks stricter but never switch one off or send fewer photos than the tenant needs.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/policies/enrol_requirement_policy.py
@lld-synced v0.1
@status   built
@story    US-API01-003
@subtask  ST-API01-003-BE-05
@contract C-API01-01
@owasp   A01 AC-SEC-API-01-14
@owasp   A04 AC-SEC-API-01-14
"""

from dataclasses import dataclass

from libs.common import InvalidRequestException
from libs.pipeline.ports.policy_reader_port import PolicyReaderPort, prepare_policy


@dataclass(frozen=True)
class EnrolRequirement:
    liveness_on: bool
    min_photos: int


class EnrolRequirementPolicy:
    """
    @class EnrolRequirementPolicy
    @story US-API01-003
    @subtask ST-API01-003-BE-05
    @contract C-API01-01
    @owasp A01 AC-SEC-API-01-14
    @owasp A04 AC-SEC-API-01-14
    In plain words: `effective(tenant_id, caller_require_liveness, photo_count)` returns the requirement the server enforces.
    @dependencies PolicyReaderPort
    Class RTM: US-API01-003 | ST-API01-003-BE-05 | C-API01-01 | A01 AC-SEC-API-01-14; A04 AC-SEC-API-01-14
    """

    def __init__(self, reader: PolicyReaderPort) -> None:
        self._reader = reader

    async def prepare(self, tenant_id: str) -> None:
        """Loads the saved values of the tenant when the reader keeps them."""
        await prepare_policy(self._reader, tenant_id)

    def effective(self, tenant_id: str, caller_require_liveness: bool | None, photo_count: int) -> EnrolRequirement:
        """
        @method EnrolRequirementPolicy.effective
        @story US-API01-003
        Step 1 reads the tenant policy; step 2 turns liveness on if the tenant or the caller says on (a False or missing
        flag changes nothing); step 3 refuses fewer photos than the tenant minimum with 400 naming `frames`.
        """
        tenant = self._reader.read(tenant_id)
        if photo_count < tenant.min_photos:
            raise InvalidRequestException([("frames", "too_few")])
        return EnrolRequirement(liveness_on=bool(tenant.liveness_check_on or caller_require_liveness is True), min_photos=tenant.min_photos)
