"""
@file     libs/database/services/test_unit_of_work_service.py
@module   Input handling
@description
  one transaction, rollback on any error;  for forced-failure tests.
  In plain words: one transaction, rollback on any error;  for forced-failure tests. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/database/services/test_unit_of_work_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-010
@subtask  ST-SEC01-010-BE-03
"""

import asyncio

import pytest

from libs.common import BaseApiException, ConflictException, ForbiddenException, TenantScope
from libs.database.services.unit_of_work_fakes import FailAtStepFake, FakeSessionFactory
from libs.database.services.unit_of_work_service import UnitOfWorkService

SCOPE = TenantScope.for_tenant("t-1", "u-1")
STEP_COUNT = 4


def _run(service, scope, steps):
    return asyncio.run(service.run(scope, steps))


class TestUnitOfWorkService:
    """
    @class TestUnitOfWorkService
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-03
    In plain words: the tests of the unit of work: all the writes of one action stand together or none of them do.
    """

    def test_all_steps_are_committed_together_in_order(self):
        """
        @tc -
        @story US-SEC01-010
        @ac AC-SEC01-010-02
        In plain words: when every step works, all writes are saved in one commit, and the results come back in order.
        """
        factory = FakeSessionFactory()
        results = _run(UnitOfWorkService(factory), SCOPE, FailAtStepFake().steps(STEP_COUNT))
        assert results == ["step-1", "step-2", "step-3", "step-4"]
        assert factory.committed == ["step-1", "step-2", "step-3", "step-4"]
        assert factory.commits == 1 and factory.rollbacks == 0

    def test_tenant_is_bound_before_the_first_step(self):
        """
        @tc -
        @story US-SEC01-010
        @ac AC-SEC01-010-02
        In plain words: the database is told the tenant first, so row-level security holds for every step.
        """
        factory = FakeSessionFactory()
        _run(UnitOfWorkService(factory), SCOPE, FailAtStepFake().steps(2))
        assert "app.tenant_id" in factory.statements[0][0]
        assert factory.statements[0][1] == {"tenant_id": "t-1"}
        assert factory.first_write_after_statements == 1

    def test_platform_scope_uses_the_platform_role(self):
        """
        @tc -
        @story US-SEC01-010
        @ac AC-SEC01-010-02
        In plain words: platform wide work binds the audited platform role, not a tenant.
        """
        factory = FakeSessionFactory()
        _run(UnitOfWorkService(factory), TenantScope.platform_wide("p-1"), FailAtStepFake().steps(1))
        assert factory.statements[0][0].strip().upper().startswith("SET LOCAL ROLE")

    @pytest.mark.parametrize("failing", range(1, STEP_COUNT + 1))
    def test_forced_failure_at_each_step_undoes_all(self, failing):
        """
        @tc TC-SEC01-010-S02
        @story US-SEC01-010
        @ac AC-SEC01-010-02
        In plain words: a failure at any step leaves none of the earlier writes saved and gives the standard error.
        """
        factory = FakeSessionFactory()
        fake = FailAtStepFake().fail_at(failing)
        with pytest.raises(BaseApiException) as caught:
            _run(UnitOfWorkService(factory), SCOPE, fake.steps(STEP_COUNT))
        assert factory.committed == [] and factory.commits == 0 and factory.rollbacks == 1
        assert caught.value.http_status == 500 and caught.value.code
        assert "forced failure" not in str(caught.value) and "forced failure" not in caught.value.message

    @pytest.mark.parametrize("standard", [ForbiddenException("no"), ConflictException()])
    def test_a_standard_error_from_a_step_passes_through(self, standard):
        """
        @tc -
        @story US-SEC01-010
        @ac AC-SEC01-010-02
        In plain words: a deliberate refusal inside a step keeps its own code and status, and still rolls back.
        """
        factory = FakeSessionFactory()

        async def refuse(_session):
            raise standard

        steps = [*FailAtStepFake().steps(2), refuse]
        with pytest.raises(type(standard)):
            _run(UnitOfWorkService(factory), SCOPE, steps)
        assert factory.committed == [] and factory.rollbacks == 1

    def test_session_is_always_closed(self):
        """
        @tc -
        @story US-SEC01-010
        @ac AC-SEC01-010-02
        In plain words: the connection goes back after a good run and after a failed one.
        """
        factory = FakeSessionFactory()
        _run(UnitOfWorkService(factory), SCOPE, FailAtStepFake().steps(1))
        with pytest.raises(BaseApiException):
            _run(UnitOfWorkService(factory), SCOPE, FailAtStepFake().fail_at(1).steps(1))
        assert factory.opened == 2 and factory.closed == 2

    @pytest.mark.parametrize("scope", [None, "t-1", object()])
    def test_missing_scope_opens_nothing(self, scope):
        """
        @tc -
        @story US-SEC01-010
        @ac AC-SEC01-010-02
        In plain words: no tenant scope means no transaction is opened at all.
        """
        factory = FakeSessionFactory()
        with pytest.raises(ValueError):
            _run(UnitOfWorkService(factory), scope, FailAtStepFake().steps(1))
        assert factory.opened == 0

    @pytest.mark.parametrize("steps", [None, "abc", [None], [1]])
    def test_steps_must_be_a_list_of_callables(self, steps):
        """
        @tc -
        @story US-SEC01-010
        @ac AC-SEC01-010-02
        In plain words: bad steps are refused before a transaction is opened.
        """
        factory = FakeSessionFactory()
        with pytest.raises(TypeError):
            _run(UnitOfWorkService(factory), SCOPE, steps)
        assert factory.opened == 0

    def test_no_steps_commit_nothing(self):
        """
        @tc -
        @story US-SEC01-010
        @ac AC-SEC01-010-02
        In plain words: an empty action is a clean no-op.
        """
        assert _run(UnitOfWorkService(FakeSessionFactory()), SCOPE, []) == []


class TestFailAtStepFake:
    """
    @class TestFailAtStepFake
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-03
    In plain words: the forced-failure stand-in does what its name says and only that.
    """

    def test_fail_at_makes_exactly_that_step_fail(self):
        """
        @tc -
        @story US-SEC01-010
        @ac AC-SEC01-010-02
        In plain words: with fail_at(2), step 1 works and step 2 raises.
        """
        factory = FakeSessionFactory()
        steps = FailAtStepFake().fail_at(2).steps(3)
        session = factory()
        assert asyncio.run(steps[0](session)) == "step-1"
        with pytest.raises(RuntimeError):
            asyncio.run(steps[1](session))

    @pytest.mark.parametrize("n", [0, -1, 5, "2", None])
    def test_fail_at_outside_the_steps_is_refused(self, n):
        """
        @tc -
        @story US-SEC01-010
        @ac AC-SEC01-010-02
        In plain words: a test cannot ask to fail a step that does not exist (which would hide a missing failure).
        """
        with pytest.raises(ValueError):
            FailAtStepFake().fail_at(n).steps(4)
