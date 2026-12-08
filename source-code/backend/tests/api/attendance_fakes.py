

from datetime import UTC, datetime

from tests.security.helpers.enroll_app_kit import body, build


class FakeAttendanceSystem:
    """
    @class FakeAttendanceSystem
    @story US-API02-015
    @subtask ST-API02-015-IN-02
    In plain words: `record(result)` is what the terminal does after the reply: it takes the employee number and time and keeps them here, in ABC's system.
    @dependencies none
    Class RTM: US-API02-015 | ST-API02-015-IN-02 | no contract
    """

    def __init__(self) -> None:
        self.entries: list[dict] = []

    def record(self, result: dict) -> dict | None:
        """
        @method FakeAttendanceSystem.record
        @story US-API02-015
        Keeps one entry (employee number and time) for a matched result; nothing for a refusal or a non-match.
        """
        data = result.get("data") or {}
        top = data.get("best_match") or data
        if not data.get("matched"):
            return None
        entry = {"employee_number": top.get("external_user_id"), "at": datetime.now(UTC).isoformat()}
        self.entries.append(entry)
        return entry


class TestAttendanceFakes:
    """
    @class TestAttendanceFakes
    @story US-API02-015
    @subtask ST-API02-015-IN-02
    In plain words: attendance is kept by ABC's system; the recognition API returns the recognition result only.
    """

    def test_tc_api02_015_p02(self):
        """
        @tc TC-API02-015-P02
        @story US-API02-015
        """
        kit, attendance = build(), FakeAttendanceSystem()
        kit.enrol(payload=body("E-1", "face-1"))
        entry = attendance.record(kit.verify(person="E-1", face="face-1").json())
        assert entry["employee_number"] == "E-1" and len(attendance.entries) == 1
        assert attendance.record(kit.verify(person="E-1", face="face-other").json()) is None

    def test_tc_api02_015_e02(self):
        """
        @tc TC-API02-015-E02
        @story US-API02-015
        """
        kit = build()
        kit.enrol(payload=body("E-1", "face-1"))
        text = str(kit.verify(person="E-1", face="face-1").json()) + str(kit.identify(face="face-1").json())
        for word in ("shift", "late", "attendance", "check_in", "punch"):
            assert word not in text.lower()
