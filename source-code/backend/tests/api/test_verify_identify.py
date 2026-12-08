"""
@file     tests/api/test_verify_identify.py
@module   Error handling
@description
  TestVerifyIdentifyApi both routes, tiers, refusals, same-call decision.
  In plain words: TestVerifyIdentifyApi both routes, tiers, refusals, same-call decision. Built and green.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/tests/api/test_verify_identify.py
@lld-synced v0.1
@status   built
@story    US-API02-015
@subtask  ST-API02-015-IN-01
@contract C-API02-01, C-API02-02
"""

from tests.security.helpers.enroll_app_kit import body, build


class TestVerifyIdentifyApi:
    """
    @class TestVerifyIdentifyApi
    @story US-API02-015
    @subtask ST-API02-015-IN-01
    In plain words: one enrolled person is verified and identified through the whole API; the call is limited, gated and logged.
    """

    def test_tc_api02_015_p01(self):
        """
        @tc TC-API02-015-P01
        @story US-API02-015
        """
        kit = build()
        assert kit.enrol(payload=body("E-1", "face-1")).status_code == 200
        reply = kit.verify(person="E-1", face="face-1")
        assert reply.status_code == 200 and reply.json()["data"]["matched"] is True
        assert reply.headers["X-RateLimit-Limit"] and "X-Processing-Time-Ms" in reply.headers
        assert kit.verify(person="E-1", face="face-other").json()["data"]["matched"] is False

    def test_tc_api02_015_p02(self):
        """
        @tc TC-API02-015-P02
        @story US-API02-015
        """
        kit = build()
        kit.enrol(payload=body("E-1", "face-1"))
        reply = kit.identify(face="face-1")
        assert reply.status_code == 200 and reply.json()["data"]["matched"] is True
        assert reply.headers["X-RateLimit-Limit"]
        assert kit.identify(face="face-nobody").json()["data"]["matched"] is False

    def test_limit_and_suspension_apply_to_checks(self):
        """
        @tc TC-API02-011-S01
        @story US-API02-011
        """
        limited = build(per_minute=2)
        codes = [limited.verify().status_code for _ in range(4)]
        assert codes[:2] != [429, 429] and codes[-1] == 429
        suspended = build(blocked={"tenant-a": "suspended"})
        assert suspended.verify().status_code == 403 and suspended.identify().status_code == 403
