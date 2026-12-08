"""
@file     tests/security/test_tenant_boundary_enroll.py
@module   Device API: enrolment
@description
  Two tenants and the same face: nothing crosses.
  In plain words: a key of one tenant never creates, replaces, reads or matches anything of another.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/tests/security/test_tenant_boundary_enroll.py
@lld-synced v0.1
@status   built
@story    US-API01-014
@subtask  ST-API01-014-IN-01
"""
from tests.security.helpers.enroll_app_kit import TENANT_A, TENANT_B, body, build


class TestTenantBoundaryEnroll:
    """
    @class TestTenantBoundaryEnroll
    @story US-API01-014
    @subtask ST-API01-014-IN-01
    @owasp A01 AC-SEC-API-01-03
    In plain words: the tenant is the tenant of the key; the same person and the same face in two tenants stay two separate people.
    """

    def test_tc_api01_014_s01_a_foreign_tenant_in_the_body_is_refused_and_nothing_of_b_changes(self):
        """
        @tc TC-API01-014-S01
        @story US-API01-014
        @owasp A01 AC-SEC-API-01-03
        """
        kit = build()
        kit.enrol("key-b", body("E-100", "face-b"))
        before = dict(kit.employees.rows), list(kit.templates.rows)
        for field, value in (("tenant_id", TENANT_B), ("tenant", TENANT_B), ("company", "tenant-b")):
            response = kit.enrol("key-a", {**body("E-100", "face-a"), field: value})
            assert response.status_code == 400, field
        assert (dict(kit.employees.rows), list(kit.templates.rows)) == before

    def test_the_same_id_and_group_in_two_tenants_are_two_employees_with_their_own_faces(self):
        """
        @tc TC-API01-014-S02
        @story US-API01-014
        @owasp A01 AC-SEC-API-01-03
        """
        kit = build()
        assert kit.enrol("key-a", body("E-100", "same-face")).json()["data"]["template_version"] == 1
        assert kit.enrol("key-b", body("E-100", "same-face")).json()["data"]["template_version"] == 1
        assert {t for t, _g, _e in kit.employees.rows} == {TENANT_A, TENANT_B}
        assert kit.enrol("key-a", body("E-100", "newer-face")).json()["data"]["template_version"] == 2
        assert kit.enrol("key-b", body("E-100", "same-face")).json()["data"]["template_version"] == 2

    def test_tenant_a_cannot_verify_or_find_a_person_enrolled_by_tenant_b(self):
        """
        @tc TC-API01-014-S03
        @story US-API01-014
        @owasp A01 AC-SEC-API-01-03
        """
        kit = build()
        kit.enrol("key-b", body("E-900", "face-secret"))
        assert kit.verify("key-a", person="E-900", face="face-secret").json()["error"]["code"] == "USER_NOT_ENROLLED"
        assert kit.identify("key-a", face="face-secret").json()["data"]["matched"] is False
        assert kit.verify("key-b", person="E-900", face="face-secret").json()["data"]["matched"] is True

    def test_an_id_that_exists_only_in_b_gives_a_the_same_answer_as_an_id_that_exists_nowhere(self):
        """
        @tc -
        @story US-API01-014
        @owasp A01 AC-SEC-API-01-03
        """
        kit = build()
        kit.enrol("key-b", body("E-900", "face-secret"))
        only_in_b = kit.verify("key-a", person="E-900", face="x").json()
        nowhere = kit.verify("key-a", person="E-404", face="x").json()
        assert only_in_b["error"]["code"] == nowhere["error"]["code"] and only_in_b["error"]["message"] == nowhere["error"]["message"]

    def test_the_call_log_row_carries_the_tenant_of_the_key_only(self):
        """
        @tc -
        @story US-API01-014
        """
        kit = build()
        kit.enrol("key-a", body())
        kit.enrol("key-b", body())
        assert [row.tenant_id for row in kit.log.rows] == [TENANT_A, TENANT_B]
