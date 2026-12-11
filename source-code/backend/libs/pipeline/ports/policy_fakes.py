"""
@file     libs/pipeline/ports/policy_fakes.py
@module   Platform security
@description
  Stand-in tenant policy reader: the platform defaults.
  In plain words: every check on, standalone on, infrared off, weaker tier allowed, no candidate list for devices.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/ports/policy_fakes.py
@lld-synced v0.1
@status   built
@story    US-API01-003
@subtask  ST-API01-003-BE-04
"""

from dataclasses import replace

from libs.pipeline.ports.policy_reader_port import TenantCheckPolicy


class DefaultPolicyReader:
    """
    @class DefaultPolicyReader
    @story US-API01-003
    @subtask ST-API01-003-BE-04
    In plain words: `read(tenant_id)` gives the same platform defaults to every tenant until the policy service (EPIC-TEN-06) exists: threshold 0.42 (lowest 0.3),
    presence and live-person checks on, one photo is enough, standalone call on, infrared off, weaker tier allowed, no ranked candidates for device keys.
    @dependencies PolicyReaderPort
    Class RTM: US-API01-003 | ST-API01-003-BE-04 | no contract
    """

    POLICY = TenantCheckPolicy(threshold=0.42, min_threshold=0.30, presence_check_on=True, liveness_check_on=True, min_photos=1, standalone_liveness_on=True,
                               infrared_on=False, weaker_tier_allowed=True, candidates_to_device=False)

    def __init__(self, check_photos: int = 1) -> None:
        self._check_photos = check_photos

    def read(self, tenant_id: str) -> TenantCheckPolicy:
        """
        @method DefaultPolicyReader.read
        @story US-API01-003
        """
        return self.POLICY if self._check_photos == 1 else replace(self.POLICY, check_photos=self._check_photos)
