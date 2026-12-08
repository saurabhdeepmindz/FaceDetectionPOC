"""
@file     libs/tenants/services/test_allowance_warning_service.py
@module   Tenant limits
@description
  Tests of the daily 80 per cent warning.
  In plain words: warned once a month, only at the line, with that tenant's own figures in the audit.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-008
@subtask  ST-PLT02-008-BE-05
"""
import asyncio
import uuid
from datetime import UTC, datetime

from libs.common import FakeClock
from libs.tenants import AllowanceWarningService, DueTenant


class Repo:
    def __init__(self, rows):
        self.rows, self.flags = rows, set()

    async def candidates(self, month):
        return [r for r in self.rows if (r.tenant_id, month) not in self.flags]

    async def raise_flag(self, tenant_id, month):
        if (tenant_id, month) in self.flags:
            return False
        self.flags.add((tenant_id, month))
        return True


class Unit:
    def __init__(self):
        self.scopes = []

    async def run(self, scope, steps):
        self.scopes.append(scope)
        for step in steps:
            await step(None)


def build(rows, clock):
    repo, unit, audits = Repo(rows), Unit(), []

    async def audit(actor, target, tenant_id, details):
        audits.append((actor, target, tenant_id, details))

    return AllowanceWarningService(unit, lambda s: repo, audit, clock), repo, unit, audits


class TestAllowanceWarningService:
    def test_only_tenants_at_80_percent_or_more_are_warned_with_their_own_figures(self):
        """@tc TC-PLT02-008-J04"""
        a, b, c = uuid.uuid4(), uuid.uuid4(), uuid.uuid4()
        svc, repo, unit, audits = build([DueTenant(a, 800, 1000), DueTenant(b, 799, 1000), DueTenant(c, 50, 10)], FakeClock(datetime(2026, 12, 8, tzinfo=UTC)))
        done = asyncio.run(svc.run())
        assert {d["tenant_id"] for d in done} == {a, c} and unit.scopes[0].is_platform
        assert [x[3] for x in audits if x[2] == a] == [{"event": "allowance_warning_raised", "month": "2026-12-01", "used": 800, "allowance": 1000, "percent": 80}]
        assert all(set(x[3]) == {"event", "month", "used", "allowance", "percent"} for x in audits) and len(audits) == 2

    def test_a_second_pass_in_the_same_month_warns_nobody_again(self):
        """@tc TC-PLT02-008-J05"""
        a = uuid.uuid4()
        svc, repo, unit, audits = build([DueTenant(a, 900, 1000)], FakeClock(datetime(2026, 12, 8, tzinfo=UTC)))
        assert len(asyncio.run(svc.run())) == 1 and asyncio.run(svc.run()) == [] and len(audits) == 1

    def test_the_next_month_can_warn_again(self):
        """@tc TC-PLT02-008-J06"""
        a = uuid.uuid4()
        clock = FakeClock(datetime(2026, 12, 31, tzinfo=UTC))
        svc, repo, unit, audits = build([DueTenant(a, 900, 1000)], clock)
        asyncio.run(svc.run())
        clock.advance(days=1)
        assert len(asyncio.run(svc.run())) == 1 and audits[-1][3]["month"] == "2027-01-01"

    def test_a_pass_with_nobody_due_writes_nothing(self):
        """@tc TC-PLT02-008-E03"""
        svc, repo, unit, audits = build([], FakeClock(datetime(2026, 12, 8, tzinfo=UTC)))
        assert asyncio.run(svc.run()) == [] and audits == []


class TestAllowanceWarningLoop:
    def test_the_loop_survives_a_failing_pass_and_stops_when_told(self):
        """@tc TC-PLT02-008-E04"""
        class Failing(Repo):
            def __init__(self):
                super().__init__([])
                self.calls = 0

            async def candidates(self, month):
                self.calls += 1
                if self.calls == 1:
                    raise RuntimeError("db down password=hunter2")
                return []

        async def go():
            repo, stop = Failing(), asyncio.Event()
            svc = AllowanceWarningService(Unit(), lambda s: repo, lambda *a: None, FakeClock(datetime(2026, 12, 8, tzinfo=UTC)))
            task = asyncio.create_task(svc.run_forever(stop, idle_seconds=0.01))
            while repo.calls < 2:
                await asyncio.sleep(0.01)
            stop.set()
            await asyncio.wait_for(task, 2)
            return repo.calls
        assert asyncio.run(go()) >= 2
