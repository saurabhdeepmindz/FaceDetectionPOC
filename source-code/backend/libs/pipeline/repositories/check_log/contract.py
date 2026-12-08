"""
@file     libs/pipeline/repositories/check_log/contract.py
@module   Device API: call log
@description  The contract of the call log store is CheckLogPort.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none (item 3 wiring; change-list item 90)
@lld-synced v0.1
@status   built
@story    US-API01-010
@subtask  ST-API01-010-BE-01
"""
from libs.pipeline.ports.check_log_port import CallRow, CheckLogPort

__all__ = ["CallRow", "CheckLogPort"]
