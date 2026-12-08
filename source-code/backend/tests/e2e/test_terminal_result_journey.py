

from pathlib import Path

from tests.api.attendance_fakes import FakeAttendanceSystem
from tests.security.helpers.enroll_app_kit import body, build

MIGRATIONS = Path(__file__).resolve().parents[2] / "migrations" / "versions"


class TestTerminalJourney:
    """
    @class TestTerminalJourney
    @story US-API02-015
    @subtask ST-API02-015-IN-03
    In plain words: a test client plays the terminal: one call, one reply with the decision, nothing later.
    """

    def test_result_in_same_call_no_later_message(self):
        """
        @tc TC-API02-015-E01
        @story US-API02-015
        """
        kit, attendance = build(), FakeAttendanceSystem()
        kit.enrol(payload=body("E-7", "face-7"))
        calls_before = len(kit.log.rows)
        identified = kit.identify(face="face-7")
        verified = kit.verify(person="E-7", face="face-7")
        assert identified.status_code == verified.status_code == 200
        assert identified.json()["data"]["matched"] and verified.json()["data"]["matched"]
        assert attendance.record(identified.json())["employee_number"] == "E-7"
        assert len(kit.log.rows) == calls_before + 2  # only the two calls; nothing was sent later by the API

    def test_no_webhook_and_no_attendance_table(self):
        """
        @tc TC-API02-015-P01
        @story US-API02-015
        """
        names = " ".join(p.read_text(encoding="utf-8").lower() for p in MIGRATIONS.glob("*.py"))
        assert "attendance" not in names and "webhook" not in names
