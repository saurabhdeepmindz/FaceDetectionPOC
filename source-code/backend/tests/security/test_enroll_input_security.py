"""
@file     tests/security/test_enroll_input_security.py
@module   Device API: enrolment
@description
  Hostile and broken input on the enrol call: text fields, sizes, web addresses, replayed challenge, two calls at the same moment.
  In plain words: bad input is a 400 that names the field and saves nothing; text is kept as text; a challenge works once; two calls for one new person make one person.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/tests/security/test_enroll_input_security.py
@lld-synced v0.1
@status   built
@story    US-API01-014
@subtask  ST-API01-014-IN-02
@owasp   A03 AC-SEC-API-01-04
"""
import asyncio
import json
from pathlib import Path

import pytest

from libs.common import TenantScope
from libs.employees import EnrollmentService, StoreCommand
from libs.employees.errors.duplicate_employee_exception import DuplicateEmployeeException
from tests.security.helpers.enroll_app_kit import body, build, photo
from tests.security.helpers.memory_enrollment_kit import MemoryTemplates, MemoryUnitOfWork, OkLive

STRINGS = json.loads((Path(__file__).resolve().parents[1] / "data" / "hostile_strings.json").read_text(encoding="utf-8"))["strings"]
TEXT_FIELDS = ("full_name", "external_user_id", "group_id")


class OnceLive(OkLive):
    """A live-person port whose challenge works once, as the real one does."""

    def __init__(self) -> None:
        super().__init__(True)
        self.used: set = set()

    def consume_challenge(self, tenant_id, challenge_id):
        if (tenant_id, challenge_id) in self.used:
            return False
        self.used.add((tenant_id, challenge_id))
        return True


class TestEnrollInputSecurity:
    """
    @class TestEnrollInputSecurity
    @story US-API01-014
    @subtask ST-API01-014-IN-02
    @owasp A03 AC-SEC-API-01-04
    In plain words: hostile and broken input never reaches the store and never makes a 5xx.
    """

    @pytest.mark.parametrize("item", STRINGS, ids=[s["name"] for s in STRINGS])
    @pytest.mark.parametrize("field", TEXT_FIELDS)
    def test_tc_api01_014_s04_hostile_text_is_refused_naming_the_field_or_kept_as_plain_text(self, item, field):
        """
        @tc TC-API01-014-S04
        @story US-API01-014
        @owasp A03 AC-SEC-API-01-04
        """
        kit = build()
        response = kit.enrol(payload={**body(), field: item["value"]})
        assert response.status_code in (200, 400), (field, item["name"], response.status_code)
        assert "Traceback" not in response.text and "sqlalchemy" not in response.text.lower()
        if response.status_code == 400:
            assert field in str(response.json()["error"]) and kit.employees.rows == {} and kit.templates.rows == []
        elif field == "full_name":
            assert next(iter(kit.employees.rows.values())).full_name == item["value"]
        if "\r" in item["value"] or "\n" in item["value"]:
            assert response.status_code == 400
            assert all("\n" not in v and "\r" not in v for v in response.headers.values())

    @pytest.mark.parametrize("bad", [{"full_name": 5}, {"full_name": ""}, {"full_name": "x" * 201}, {"external_user_id": ["a"]}, {"group_id": None},
                                     {"frames": "notalist"}, {"frames": []}, {"frames": [5, 6]}, {"metadata": "text"}, {"metadata": {"a": {"b": 1}}},
                                     {"metadata": {"k" * 70: 1}}, {"metadata": {f"k{i}": i for i in range(25)}}, {"unknown_field": 1}, {"require_liveness": "yes"}])
    def test_wrong_types_lengths_ranges_and_unknown_fields_are_400_and_nothing_is_saved(self, bad):
        """
        @tc TC-API01-014-S04
        @story US-API01-014
        """
        kit = build()
        response = kit.enrol(payload={**body(), **bad})
        assert response.status_code == 400 and kit.employees.rows == {} and kit.templates.rows == [] and kit.log.rows == []

    def test_a_body_that_is_not_json_or_not_an_object_is_400(self):
        """
        @tc -
        @story US-API01-014
        """
        kit = build()
        for raw in (b"not json", b"[1,2]", b'"text"', b"null", b""):
            response = kit.client.post("/v1/faces/enroll", content=raw, headers={"X-API-Key": "key-a", "content-type": "application/json"})
            assert response.status_code == 400, raw

    def test_a_web_address_or_file_path_in_place_of_a_picture_is_never_fetched_or_read(self):
        """
        @tc TC-API01-014-S04
        @story US-API01-014
        @owasp A10 AC-SEC-API-01-04
        """
        kit = build()
        for value in ("http://169.254.169.254/latest/meta-data", "https://example.test/x.jpg", "file:///etc/passwd", "../../etc/passwd", "C:\\Windows\\win.ini"):
            response = kit.enrol(payload={**body(), "frames": [photo("ok"), value]})
            assert response.status_code == 400 and response.json()["error"]["code"] == "INVALID_IMAGE", value
        assert kit.employees.rows == {}

    def test_a_challenge_works_once_a_replay_is_refused_and_stores_nothing(self):
        """
        @tc TC-API01-014-S05
        @story US-API01-014
        @owasp A04 AC-SEC-API-01-15
        """
        kit = build(live=OnceLive())
        first = kit.enrol(payload={**body(), "challenge_id": "challenge-0000001"})
        second = kit.enrol(payload={**body("E-300", "other-face"), "challenge_id": "challenge-0000001"})
        assert first.status_code == 200 and second.status_code >= 400
        assert {key[2] for key in kit.employees.rows} == {"E-100"}

    def test_two_calls_for_the_same_new_id_at_the_same_moment_make_exactly_one_employee(self):
        """
        @tc TC-API01-014-S05
        @story US-API01-014
        @owasp A04 AC-SEC-API-01-15
        The memory store cannot race; this proves the service: the loser of a create race gets the conflict, is undone whole, and a retry
        becomes an update. The database side (unique key under two live connections) is in tests/postgres/test_biometrics_on_postgres.py.
        """
        from tests.security.helpers.memory_enrollment_kit import MemoryEmployees

        class RacingEmployees(MemoryEmployees):
            """The second creator finds the row the first one just made: the unique key refuses it."""

            async def create(self, session, scope, group_id, external_user_id, full_name, metadata):
                if (scope.tenant_id, group_id, external_user_id) in self.rows or getattr(self, "lost", False):
                    raise DuplicateEmployeeException()
                return await super().create(session, scope, group_id, external_user_id, full_name, metadata)

            async def get_for_update(self, session, scope, group_id, external_user_id):
                return None if getattr(self, "blind", False) else await super().get_for_update(session, scope, group_id, external_user_id)

        employees, templates = RacingEmployees(), MemoryTemplates()
        service = EnrollmentService(MemoryUnitOfWork(employees, templates), employees, templates)
        scope = TenantScope.for_tenant("tenant-a", "k")

        def command(name):
            return StoreCommand(scope, "g", "E-1", name, {}, (0.5,) * 512, "m", {})

        async def both():
            first = await service.store(command("first"))
            employees.blind = True  # the second request looked before the first had written
            with pytest.raises(DuplicateEmployeeException):
                await service.store(command("second"))
            employees.blind = False
            retry = await service.store(command("retry"))
            return first, retry

        first, retry = asyncio.run(both())
        assert len(employees.rows) == 1 and (first.created, retry.created) == (True, False)
        assert len(templates.current(next(iter(employees.rows.values())).id)) == 1 and len(templates.rows) == 2

    def test_a_conflict_on_create_is_a_409_and_a_retry_succeeds(self):
        """
        @tc -
        @story US-API01-014
        """
        kit = build()
        real, state = kit.employees.create, {"first": True}

        async def create(*args, **kwargs):
            if state["first"]:
                state["first"] = False
                raise DuplicateEmployeeException()
            return await real(*args, **kwargs)

        kit.employees.create = create
        lost = kit.enrol()
        assert lost.status_code == 409 and lost.json()["error"]["code"] == "DUPLICATE_EMPLOYEE"
        assert kit.employees.rows == {} and kit.templates.rows == []
        assert kit.enrol().status_code == 200 and len(kit.employees.rows) == 1
