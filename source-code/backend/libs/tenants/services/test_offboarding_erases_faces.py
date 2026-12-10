"""
@file     libs/tenants/services/test_offboarding_erases_faces.py
@module   Privacy
@description
  Tests that offboarding a tenant deletes its face data in the same unit of work.
  In plain words: offboarded erases the face storage and says how many rows in the audit entry; suspended does not; a wrong confirmation erases nothing.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-004, US-API07-004
@subtask  ST-API07-004-BE-01
@owasp    A01
"""
import asyncio
import uuid
from types import SimpleNamespace

import pytest

from libs.common import InvalidRequestException, TenantScope
from libs.tenants import TenantLifecycleService

T = uuid.uuid4()


class Unit:
    async def run(self, scope, steps):
        return [await step(None) for step in steps]


class Tenants:
    def __init__(self):
        self.tenant = SimpleNamespace(status="active", short_code="abc", keep_months=12)

    def __call__(self, session):
        return self

    async def get_by_id(self, tenant_id):
        return self.tenant

    async def update_status(self, tenant_id, current, target, keep):
        self.tenant.status = target
        return True


def make():
    tenants, calls, entries = Tenants(), [], []

    async def audit(actor, target, tenant_id, details):
        entries.append(details)

    async def erase(session, tenant_id):
        calls.append(tenant_id)
        return 7

    return TenantLifecycleService(Unit(), tenants, lambda s: None, audit, erase_faces=erase), calls, entries


def change(service, target, confirm=None):
    return asyncio.run(service.change_status(TenantScope.platform_wide("p-1"), "p-1", T, target, confirm, "owner request"))


class TestOffboardingErasesFaces:
    def test_offboarding_erases_the_face_data_and_the_audit_entry_counts_it(self):
        """@tc TC-API07-004-P80"""
        service, calls, entries = make()
        change(service, "offboarded", "ABC")
        assert calls == [T] and entries[0]["face_rows_erased"] == 7

    def test_suspending_keeps_the_face_data(self):
        """@tc TC-API07-004-S80"""
        service, calls, entries = make()
        change(service, "suspended")
        assert calls == [] and "face_rows_erased" not in entries[0]

    def test_a_wrong_confirmation_erases_nothing(self):
        """@tc TC-API07-004-S81"""
        service, calls, _ = make()
        with pytest.raises(InvalidRequestException):
            change(service, "offboarded", "wrong")
        assert calls == []
