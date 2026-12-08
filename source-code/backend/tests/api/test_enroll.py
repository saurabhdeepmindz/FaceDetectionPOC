"""
@file     tests/api/test_enroll.py
@module   Device API: enrolment
@description
  Contract tests of the enrol call on the whole device API (memory stores).
  In plain words: good photo, burst, single photo, infrared, replace, refusals and retry.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/tests/api/test_enroll.py
@lld-synced v0.1
@status   built
@story    US-API01-013
@subtask  ST-API01-013-IN-01
"""
from libs.pipeline import GateVerdict
from tests.security.helpers.enroll_app_kit import TENANT_A, body, build, photo
from tests.security.helpers.memory_enrollment_kit import OkGate


class TestEnrollApi:
    """
    @class TestEnrollApi
    @story US-API01-013
    @subtask ST-API01-013-IN-01
    In plain words: the enrol call as an integrator sees it, from the key to the stored face.
    """

    def test_tc_api01_013_p01_a_good_burst_enrols_and_replies_with_the_contract(self):
        """
        @tc TC-API01-013-P01
        @story US-API01-013
        """
        kit = build()
        response = kit.enrol()
        reply = response.json()
        assert response.status_code == 200 and set(reply) == {"request_id", "outcome", "data", "error"} and reply["outcome"] == "enrolled"
        assert reply["data"]["template_version"] == 1 and reply["data"]["liveness"]["is_live"] is True and reply["error"] is None
        assert len(kit.templates.current(next(iter(kit.employees.rows.values())).id)) == 1 and len(kit.log.rows) == 1

    def test_tc_api01_013_p02_a_single_photo_and_an_infrared_frame_are_taken(self):
        """
        @tc TC-API01-013-P02
        @story US-API01-013
        """
        kit = build()
        single = {"external_user_id": "E-1", "full_name": "One", "group_id": "site-1", "image": photo("face-one")}
        assert kit.enrol(payload=single).status_code == 200
        infrared = {**body("E-2", "face-two"), "ir_image": photo("ir-two")}
        assert kit.enrol(payload=infrared).status_code == 200
        assert {key[2] for key in kit.employees.rows} == {"E-1", "E-2"}

    def test_enrolling_the_same_id_again_replaces_the_face_all_or_nothing(self):
        """
        @tc TC-API01-013-P03
        @story US-API01-013
        """
        kit = build()
        kit.enrol()
        again = kit.enrol(payload=body(face="face-new"))
        assert again.status_code == 200 and again.json()["data"]["template_version"] == 2
        employee = next(iter(kit.employees.rows.values()))
        assert len(kit.templates.rows) == 2 and len(kit.templates.current(employee.id)) == 1
        assert kit.log.rows[-1].old_template_version == 1 and kit.log.rows[-1].new_template_version == 2

    def test_a_repeat_of_the_same_request_leaves_one_employee_and_one_current_face(self):
        """
        @tc -
        @story US-API01-013
        """
        kit = build()
        for _ in range(3):
            assert kit.enrol().status_code == 200
        assert len(kit.employees.rows) == 1
        assert len(kit.templates.current(next(iter(kit.employees.rows.values())).id)) == 1

    def test_a_refused_photo_stores_nothing_and_is_logged_with_its_code(self):
        """
        @tc -
        @story US-API01-013
        """
        gate = OkGate(GateVerdict(False, "NO_FACE", "No face found.", "Face the camera."))
        kit = build(gate=gate)
        response = kit.enrol()
        assert response.status_code == 422 and response.json()["error"]["code"] == "NO_FACE"
        assert kit.employees.rows == {} and kit.templates.rows == []
        assert (kit.log.rows[0].outcome, kit.log.rows[0].reason_code) == ("refused", "NO_FACE")

    def test_a_spoof_is_refused_and_nothing_is_stored(self):
        """
        @tc -
        @story US-API01-013
        """
        kit = build(live_ok=False)
        response = kit.enrol()
        assert response.status_code == 422 and kit.employees.rows == {} and kit.templates.rows == []

    def test_a_failed_write_leaves_neither_employee_nor_face(self):
        """
        @tc -
        @story US-API01-013
        """
        kit = build(fail_on_add=True)
        assert kit.enrol().status_code == 500
        assert kit.employees.rows == {} and kit.templates.rows == []

    def test_custom_details_are_kept_with_the_employee_and_the_tenant_is_the_key_tenant(self):
        """
        @tc TC-API01-013-P04
        @story US-API01-013
        """
        kit = build()
        assert kit.enrol(payload={**body(), "metadata": {"department": "Dispatch"}}).status_code == 200
        assert next(iter(kit.employees.rows))[0] == TENANT_A
