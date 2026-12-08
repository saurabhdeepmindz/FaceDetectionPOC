"""
@file     tests/security/test_security_test_kit.py
@module   Security test set
@description
  Tests of the security test kit.
  In plain words: checks the kit makes distinct synthetic tenants and keys, never fakes a sign-in on its
  own, and that tests here are marked `security`.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/conftest.py
@lld-synced v0.1
@status   built
@story    US-SEC01-028
@subtask  ST-SEC01-028-IN-01
"""
import pytest
from starlette.applications import Starlette
from starlette.responses import PlainTextResponse
from starlette.routing import Route


class TestSecurityTestKit:
    """
    @class TestSecurityTestKit
    @story US-SEC01-028
    @subtask ST-SEC01-028-IN-01
    In plain words: the tests of the kit itself.
    """

    def test_tenants_and_keys_are_distinct_and_stable(self, kit):
        """
        @tc -
        @story US-SEC01-028
        In plain words: two tenants differ; a tenant keeps one key, and another tenant has another key.
        """
        a, b = kit.make_tenant(), kit.make_tenant("named")
        assert a["tenant_id"] != b["tenant_id"] and b["name"] == "named"
        assert kit.key_for(a) == kit.key_for(a) != kit.key_for(b)

    def test_client_as_needs_a_real_application(self, kit):
        """
        @tc -
        @story US-SEC01-028
        In plain words: with no application plugged in the kit refuses, so a test cannot pass on a fake guard.
        """
        with pytest.raises(LookupError):
            kit.client_as("TENANT_ADMIN")

    def test_client_as_sends_the_issued_session(self, kit):
        """
        @tc -
        @story US-SEC01-028
        In plain words: the client carries what the plugged-in sign-in produced for that role.
        """
        async def who(request):
            return PlainTextResponse(request.headers.get("x-test-session", ""))

        kit.use_app(lambda: Starlette(routes=[Route("/who", who)]), lambda app, role: {"x-test-session": role})
        assert kit.client_as("VIEWER").get("/who").text == "VIEWER"

    def test_fake_clock_moves_by_hand(self, fake_clock):
        """
        @tc -
        @story US-SEC01-028
        In plain words: the fake clock stands still until the test moves it.
        """
        start = fake_clock.now_utc()
        assert fake_clock.now_utc() == start
        assert (fake_clock.advance(seconds=30) - start).total_seconds() == 30

    @pytest.mark.parametrize("n", [1])
    def test_tests_here_are_marked_security(self, request, n):
        """
        @tc -
        @story US-SEC01-028
        In plain words: a test in this folder is automatically in the `security` suite.
        """
        assert request.node.get_closest_marker("security") is not None
