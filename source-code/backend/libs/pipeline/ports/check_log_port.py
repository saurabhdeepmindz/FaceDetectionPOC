"""
@file     libs/pipeline/ports/check_log_port.py
@module   Device API: call record
@description
  The port of the call log: the row of one call, and the write of it. Also the usage counter port.
  In plain words: every call leaves one row; the row has no image, no template and no employee name.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/ports/check_log_port.py
@lld-synced v0.1
@status   built
@story    US-API01-010
@subtask  ST-API01-010-BE-01
"""

from dataclasses import dataclass, field
from typing import Protocol


@dataclass(frozen=True)
class CallRow:
    """One row of the call log. The columns of DR-12 (gate_figures, strictness_used, liveness_pass_mark, photos_count, is_test) are included."""

    occurred_at: str
    tenant_id: str
    key_prefix: str
    group_id: str
    call: str
    outcome: str
    reason_code: str | None
    request_id: str
    timings_ms: dict
    gate_figures: dict = field(default_factory=dict)
    strictness_used: str | None = None
    liveness_pass_mark: float | None = None
    photos_count: int = 0
    is_test: bool = False
    old_template_version: int | None = None
    new_template_version: int | None = None
    external_user_id: str | None = None  # R127: the outside ID of the person the call matched (or claimed, for a verify); never a name
    match_score: float | None = None  # R127: the best similarity of the comparison, 0 to 1


class CheckLogPort(Protocol):
    """
    @class CheckLogPort
    @story US-API01-010
    @subtask ST-API01-010-BE-01
    In plain words: `write(row)` stores one row; a failure is raised, not hidden.
    @dependencies CallRow
    Class RTM: US-API01-010 | ST-API01-010-BE-01 | no contract
    """

    async def write(self, row: CallRow) -> None: ...


class UsageCounterPort(Protocol):
    """Counts a call against the check allowance: a verify or identify that ran the comparison counts one check and its photos; enrolment, a refused call and a failed call pass `count=False` (CD-17)."""

    async def count(self, tenant_id: str, count: bool, photos: int = 0, kind: str | None = None) -> None: ...
