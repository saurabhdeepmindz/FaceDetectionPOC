"""
@file     tests/e2e/test_enroll_verify_list_journey.py
@module   Device API: enrolment
@description
  The whole path: enrol, then verify, identify and see the employee (memory stores).
  In plain words: an enrolled person is verified and identified in the group; another person and another group are not matched.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/tests/e2e/test_enroll_verify_list_journey.py
@lld-synced v0.1
@status   built
@story    US-API01-013
@subtask  ST-API01-013-IN-02
"""
from tests.security.helpers.enroll_app_kit import body, build


class TestEnrollJourney:
    """
    @class TestEnrollJourney
    @story US-API01-013
    @subtask ST-API01-013-IN-02
    In plain words: workflow W5, enrol an employee through the API and use the face right away.
    """

    def test_enrol_then_verify_then_list(self):
        """
        @tc TC-API01-013-E01
        @story US-API01-013
        The employee list screen is EPIC-TEN-02; here the list is the identify search of the group, which reads the same stored faces.
        """
        kit = build()
        assert kit.enrol(payload=body("E-100", "face-asha")).status_code == 200
        assert kit.enrol(payload=body("E-200", "face-ravi")).status_code == 200
        verified = kit.verify(person="E-100", face="face-asha").json()["data"]
        assert verified["matched"] is True and verified["similarity"] > 0.99
        assert kit.verify(person="E-100", face="face-ravi").json()["data"]["matched"] is False
        found = kit.identify(face="face-ravi").json()["data"]
        assert found["matched"] is True and found["best_match"]["external_user_id"] == "E-200"
        assert kit.identify(face="face-nobody").json()["data"]["matched"] is False

    def test_a_replaced_face_is_the_one_that_matches_afterwards(self):
        """
        @tc -
        @story US-API01-013
        """
        kit = build()
        kit.enrol(payload=body("E-100", "face-before"))
        kit.enrol(payload=body("E-100", "face-after"))
        assert kit.verify(person="E-100", face="face-after").json()["data"]["matched"] is True
        assert kit.verify(person="E-100", face="face-before").json()["data"]["matched"] is False
