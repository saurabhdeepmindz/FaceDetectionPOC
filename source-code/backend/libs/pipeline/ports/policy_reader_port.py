"""
@file     libs/pipeline/ports/policy_reader_port.py
@module   Device API: capture stage
@description
  The port that reads the tenant's check settings, and the settings it returns.
  In plain words: the tenant, not the caller, says which checks are on and how many photos are needed.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/ports/policy_reader_port.py
@lld-synced v0.1
@status   built
@story    US-API01-003
@subtask  ST-API01-003-BE-03
"""

from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class TenantCheckPolicy:
    """The settings of one tenant that the device calls obey."""

    threshold: float
    min_threshold: float
    presence_check_on: bool
    liveness_check_on: bool
    min_photos: int
    standalone_liveness_on: bool
    infrared_on: bool
    weaker_tier_allowed: bool
    candidates_to_device: bool
    min_face_px: int | None = None  # saved value of the tenant; None = the platform profile applies
    max_head_angle_deg: int | None = None
    check_photos: int = 1  # R124: the fewest photos a verify or identify call must send (platform setting; 1 = one photo is enough)


async def prepare_policy(reader: object, tenant_id: str) -> None:
    """Lets a reader that keeps saved values load them for this tenant before the synchronous `read` (a reader without `prepare` is left alone)."""
    prepare = getattr(reader, "prepare", None)
    if prepare is not None:
        await prepare(tenant_id)


class PolicyReaderPort(Protocol):
    """
    @class PolicyReaderPort
    @story US-API01-003
    @subtask ST-API01-003-BE-03
    In plain words: `read(tenant_id)` returns the `TenantCheckPolicy` (a cached read in the real class).
    @dependencies TenantCheckPolicy
    Class RTM: US-API01-003 | ST-API01-003-BE-03 | no contract
    """

    def read(self, tenant_id: str) -> TenantCheckPolicy: ...
