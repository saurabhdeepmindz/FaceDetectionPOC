"""
@file     libs/usage/repositories/usage_counter/contract.py
@module   Platform metering
@description  The contract of the usage store (same shape as the pipeline's UsageCounterPort; usage sits below pipeline).
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none (item 3 wiring; change-list item 91)
@lld-synced v0.1
@status   built
@story    US-API01-010
@subtask  ST-API01-010-BE-04
"""
from typing import Protocol


class UsageCounterStore(Protocol):
    """Counts one chargeable check for a tenant when `count` is true (the pipeline library's UsageCounterPort has the same shape)."""

    async def count(self, tenant_id: str, count: bool, photos: int = 0, kind: str | None = None) -> None: ...


__all__ = ["UsageCounterStore"]
