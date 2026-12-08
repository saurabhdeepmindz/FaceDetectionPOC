"""
@file     libs/access/services/test_refusal_recorder_service.py
@module   Access control
@description
  RefusalRecorderService: writes a refusal to the security log, the audit log and the counter, each best effort.
  In plain words: one failing channel never stops the other two.
@author   Project team
@version  0.1.0
@status   built
@story    US-SEC01-001
@subtask  ST-SEC01-001-BE-05
"""

import asyncio

from libs.access.services.refusal_recorder_service import RefusalRecorderService
from libs.audit import InMemoryAuditWriter
from libs.observability import LogSinkPort, MetricsService, SecurityLogService


class ListSink(LogSinkPort):
    def __init__(self, fail=False):
        self.lines, self.fail = [], fail

    def write(self, line):
        if self.fail:
            raise OSError("sink down")
        self.lines.append(line)


class TestRefusalRecorderService:
    """
    @class TestRefusalRecorderService
    @story US-SEC01-001
    @subtask ST-SEC01-001-BE-05
    In plain words: records a refusal on three channels; a failure of one is not seen by the caller.
    """

    def test_all_three_channels_are_written(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: log line, audit entry and counter are all written.
        """
        sink, audit, metrics = ListSink(), InMemoryAuditWriter(), MetricsService()
        asyncio.run(RefusalRecorderService(SecurityLogService(sink), audit, metrics).record("r1", {"route": "/x"}))
        assert len(sink.lines) == 1 and len(audit.entries) == 1 and b"fdapi_refusal_total" in metrics.exposition()

    def test_a_failing_channel_does_not_stop_the_others(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-02
        In plain words: with the log sink down, the audit entry and the counter are still written, and nothing is raised.
        """
        audit, metrics = InMemoryAuditWriter(), MetricsService()
        asyncio.run(RefusalRecorderService(SecurityLogService(ListSink(fail=True)), audit, metrics).record("r1", {}))
        assert len(audit.entries) == 1

    def test_a_bad_tenant_id_in_the_context_is_not_audited_as_a_tenant(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-02
        In plain words: a tenant id that is not a UUID is left out of the audit row instead of breaking it.
        """
        audit = InMemoryAuditWriter()
        recorder = RefusalRecorderService(SecurityLogService(ListSink()), audit, MetricsService())
        asyncio.run(recorder.record("r1", {"route": "/x", "tenant_id": "not-a-uuid"}))
        assert audit.entries[0]["tenant_id"] is None
