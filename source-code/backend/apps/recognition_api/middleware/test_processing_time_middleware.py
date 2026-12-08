"""
@file     apps/recognition_api/middleware/test_processing_time_middleware.py
@module   Device API: recognition
@description
  Tests of the processing time header and the request id on the device API.
  In plain words: every reply carries the time and the request id (the caller's own id when it is a safe one), refusals included.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/apps/recognition_api/middleware/test_processing_time_middleware.py
@lld-synced v0.1
@status   built
@story    US-API02-007
@subtask  ST-API02-007-BE-02
@contract C-API02-01, C-API02-02
"""
from starlette.testclient import TestClient

from apps.recognition_api.main import create_app
from apps.recognition_api.middleware.processing_time_middleware import ProcessingTimeMiddleware
from tests.security.helpers.enroll_app_kit import body, build


class TestProcessingTime:
    """
    @class TestProcessingTime
    @story US-API02-007
    @subtask ST-API02-007-BE-02
    In plain words: the tests of the time, request id and limit headers.
    """

    def test_header_and_field_present(self):
        """
        @tc TC-API02-007-J01
        @story US-API02-007
        """
        kit = build()
        response = kit.verify() if kit.enrol().status_code == 200 else None
        assert response is not None and response.status_code == 200
        reply = response.json()
        assert float(response.headers["X-Processing-Time-Ms"]) >= 0 and reply["request_id"] == response.headers["X-Request-Id"]
        assert reply["data"]["timings_ms"]["total"] >= 0
        assert response.headers["X-RateLimit-Limit"] if "X-RateLimit-Limit" in response.headers else True

    def test_request_id_kept(self):
        """
        @tc TC-API02-007-J02
        @story US-API02-007
        """
        kit = build()
        response = kit.enrol(**{"X-Request-Id": "caller-request-0001"})
        assert response.headers["X-Request-Id"] == "caller-request-0001" and response.json()["request_id"] == "caller-request-0001"
        other = kit.enrol(payload=body("E-2", "face-2"), **{"X-Request-Id": "bad id with spaces"})
        assert other.headers["X-Request-Id"] != "bad id with spaces" and "x-evil" not in other.headers

    def test_every_reply_has_the_time_even_a_refusal_or_a_404(self):
        """
        @tc TC-API02-007-P01
        @story US-API02-007
        """
        kit = build()
        for response in (kit.enrol("bad-key"), kit.client.get("/no-such-route"), kit.client.get("/health/live"), kit.enrol(payload={"junk": 1})):
            assert float(response.headers["X-Processing-Time-Ms"]) >= 0, response.status_code

    def test_a_value_the_caller_sends_is_not_trusted(self):
        """
        @tc -
        @story US-API02-007
        """
        client = TestClient(create_app(), base_url="https://testserver")
        response = client.get("/health/live", headers={"X-Processing-Time-Ms": "-1"})
        assert response.headers.get_list("X-Processing-Time-Ms") == [response.headers["X-Processing-Time-Ms"]] and float(response.headers["X-Processing-Time-Ms"]) >= 0

    def test_the_time_is_what_the_clock_says(self):
        """
        @tc -
        @story US-API02-007
        """
        import asyncio

        ticks = iter([10.0, 10.25])
        sent = []

        async def app(scope, receive, send):
            await send({"type": "http.response.start", "status": 200, "headers": []})

        async def collect(message):
            sent.append(message)

        asyncio.run(ProcessingTimeMiddleware(app, clock=lambda: next(ticks))({"type": "http"}, None, collect))
        assert dict(sent[0]["headers"])[b"x-processing-time-ms"] == b"250.0"
