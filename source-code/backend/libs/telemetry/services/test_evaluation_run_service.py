"""
@file     libs/telemetry/services/test_evaluation_run_service.py
@module   Accuracy and speed dashboard
@description
  Tests of the evaluation run service with stand-ins for the database and the audit.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN10-006
@subtask  ST-TEN10-006-IN-10
@owasp   A04 A08 A09
"""
import asyncio
import uuid
from datetime import UTC, datetime

import pytest

from libs.common import FakeClock
from libs.telemetry import EvaluationRunService, Trial

TENANT = uuid.uuid4()
SET = [Trial("genuine", 0.9), Trial("impostor", 0.1)]


class FakeUnit:
    def __init__(self, fail=False):
        self.scopes, self.fail = [], fail

    async def run(self, scope, steps):
        self.scopes.append(scope)
        for step in steps:
            await step(None)
        if self.fail:
            raise RuntimeError("database down")


class FakeWrite:
    def __init__(self):
        self.runs = []

    def __call__(self, session):
        return self

    async def store_run(self, run):
        self.runs.append(run)
        return 7


def make(fail=False):
    audited, write = [], FakeWrite()

    async def audit(who, tenant, event, details):
        audited.append((who, tenant, event, details))

    return EvaluationRunService(FakeUnit(fail), write, audit, FakeClock(datetime(2026, 12, 9, 10, tzinfo=UTC))), write, audited


def run(c):
    return asyncio.run(c)


class TestEvaluationRun:
    def test_a_run_is_stored_as_counts_with_a_digest_and_audited_at_start_and_end(self):
        """@tc TC-TEN10-006-S03"""
        svc, write, audited = make()
        assert run(svc.run("ops", TENANT, "ABC set", "m1", SET)) == 7
        stored = write.runs[0]
        assert (stored.dataset_label, stored.model_version, stored.genuine_trials, stored.impostor_trials, str(stored.run_date)) == ("ABC set", "m1", 1, 1, "2026-12-09")
        assert stored.results == {"far": 0.0, "frr": 0.0} and len(stored.digest) == 64
        assert [a[2] for a in audited] == ["evaluation_run_started", "evaluation_run_stored"]
        assert audited[0][3] == {"dataset": "ABC set", "model_version": "m1", "trials": 2} and audited[1][3]["run_id"] == 7

    def test_a_failure_part_way_is_raised_and_the_end_entry_is_not_written(self):
        """@tc TC-TEN10-006-S01"""
        svc, _, audited = make(fail=True)
        with pytest.raises(RuntimeError):
            run(svc.run("ops", TENANT, "ABC set", "m1", SET))
        assert [a[2] for a in audited] == ["evaluation_run_started"]

    @pytest.mark.parametrize("label,model", [("", "m1"), ("x", ""), ("x" * 121, "m1"), ("x", "m" * 81)])
    def test_a_missing_or_too_long_label_is_refused_before_anything_is_written(self, label, model):
        svc, write, audited = make()
        with pytest.raises(ValueError):
            run(svc.run("ops", TENANT, label, model, SET))
        assert write.runs == [] and audited == []
