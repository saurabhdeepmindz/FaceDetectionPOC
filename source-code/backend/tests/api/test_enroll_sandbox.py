"""
@file     tests/api/test_enroll_sandbox.py
@module   Device API: enrolment
@description
  Tests of the sandbox: a test key and the sandbox tenant.
  In plain words: a test key (sk_test_) works in the sandbox tenant only, a live key never sees it, and sandbox calls are marked and not counted.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/tests/api/test_enroll_sandbox.py
@lld-synced v0.1
@status   built
@story    US-API01-012
@subtask  ST-API01-012-BE-01
"""
from tests.security.helpers.enroll_app_kit import SANDBOX, TENANT_A, build


class TestEnrollSandbox:
    """
    @class TestEnrollSandbox
    @story US-API01-012
    @subtask ST-API01-012-BE-01
    @owasp A01 AC-SEC-API-01-03
    In plain words: a test key enrols into the sandbox tenant and the data is not seen by any live key.
    """

    def test_test_key_stays_in_sandbox(self):
        """
        @tc TC-API01-012-J01
        @story US-API01-012
        @owasp A01 AC-SEC-API-01-03
        """
        kit = build()
        assert kit.enrol("sk_test_key").status_code == 200
        assert list(kit.employees.rows) == [(SANDBOX, "site-1", "E-100")]
        assert kit.verify("key-a").json()["error"]["code"] == "USER_NOT_ENROLLED"
        assert kit.identify("key-a").json()["data"]["best_match"] is None
        live = kit.enrol("key-a")
        assert live.status_code == 200 and live.json()["data"]["template_version"] == 1
        assert {tenant for tenant, _g, _e in kit.employees.rows} == {SANDBOX, TENANT_A}

    def test_a_test_key_on_a_live_tenant_and_a_live_key_on_the_sandbox_are_both_403(self):
        """
        @tc TC-API01-012-S01
        @story US-API01-012
        @owasp A01 AC-SEC-API-01-03
        """
        kit = build()
        for key in ("sk_test_on_live", "key-live-on-sandbox"):
            response = kit.enrol(key)
            assert response.status_code == 403, key
        assert kit.employees.rows == {} and kit.templates.rows == []

    def test_the_call_log_marks_a_sandbox_call_and_the_allowance_is_not_counted(self):
        """
        @tc TC-API01-012-P03
        @story US-API01-012
        """
        kit = build()
        kit.enrol("sk_test_key")
        kit.enrol("key-a")
        marks = [row.is_test for row in kit.log.rows]
        assert marks == [True, False]
        assert kit.usage.counted == [(SANDBOX, False), (TENANT_A, False)]
