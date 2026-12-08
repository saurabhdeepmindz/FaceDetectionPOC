"""
@file     libs/tenants/services/test_tenant_gate_service.py
@module   Device API: enrolment
@description
  Tests of the tenant gate.
  In plain words: only an active tenant passes; every other state and any failure refuses.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/tenants/services/test_tenant_gate_service.py
@lld-synced v0.1
@status   built
@story    US-API01-007
@subtask  ST-API01-007-BE-07
@owasp   A01 AC-SEC-API-01-03
"""
import asyncio

import pytest

from libs.common import ForbiddenException, ServiceUnavailableException
from libs.tenants.errors.tenant_suspended_exception import TenantSuspendedException
from libs.tenants.ports.tenant_status_port import TenantState
from libs.tenants.services.tenant_gate_service import TenantGateService


class Reader:
    def __init__(self, status=None, fail=False, sandbox=False):
        self.status, self.fail, self.sandbox = status, fail, sandbox

    async def describe(self, tenant_id):
        if self.fail:
            raise RuntimeError("db down")
        return None if self.status is None else TenantState(self.status, self.sandbox)


def _run(reader, test_key=False):
    return asyncio.run(TenantGateService(reader).require_active("tenant-a", test_key))


class TestTenantGateService:
    """
    @class TestTenantGateService
    @story US-API01-007
    @subtask ST-API01-007-BE-07
    @owasp A01 AC-SEC-API-01-03
    In plain words: the tests of this piece (supporting, no TC id).
    """

    def test_an_active_tenant_passes(self):
        """
        @tc -
        @story US-API01-007
        """
        assert _run(Reader("active")) is None

    @pytest.mark.parametrize("status", ["suspended", "offboarded", None, "", "ACTIVE", "unknown"])
    def test_every_other_state_is_refused_with_the_same_reply(self, status):
        """
        @tc -
        @story US-API01-007
        """
        with pytest.raises(TenantSuspendedException) as caught:
            _run(Reader(status))
        assert (caught.value.code, caught.value.http_status) == ("TENANT_SUSPENDED", 403)

    def test_a_failing_reader_refuses_with_503(self):
        """
        @tc -
        @story US-API01-007
        """
        with pytest.raises(ServiceUnavailableException):
            _run(Reader(fail=True))

    def test_a_test_key_passes_only_in_the_sandbox_tenant_and_a_live_key_never_there(self):
        """
        @tc TC-API01-012-S01
        @story US-API01-012
        @owasp A01 AC-SEC-API-01-03
        """
        assert _run(Reader("active", sandbox=True), test_key=True) is None
        assert _run(Reader("active", sandbox=False), test_key=False) is None
        for sandbox, test_key in ((False, True), (True, False)):
            with pytest.raises(ForbiddenException):
                _run(Reader("active", sandbox=sandbox), test_key=test_key)

    def test_a_suspended_sandbox_tenant_is_refused_too(self):
        """
        @tc -
        @story US-API01-012
        """
        with pytest.raises(TenantSuspendedException):
            _run(Reader("suspended", sandbox=True), test_key=True)
