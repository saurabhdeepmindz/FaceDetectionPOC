"""
@file     tests/api/test_rate_limit_headers_on_errors.py
@module   Device API: rate limit
@description  An authenticated reply that is an error (400, 404) still carries the rate-limit headers; a reply with no key carries none.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API05-001
@subtask  ST-API05-001-BE-20
"""
from tests.api.test_erase_face_route import client


class TestRateLimitHeadersOnErrors:
    def test_a_bad_request_after_the_key_check_still_shows_the_limit(self):
        """@tc TC-API05-001-J20"""
        c, _ = client()
        r = c.delete("/v1/faces/bad", headers={"X-API-Key": "good"})
        assert r.status_code == 400 and r.headers["X-RateLimit-Limit"] and r.headers["X-RateLimit-Remaining"] == "3"

    def test_a_missing_person_still_shows_the_limit_and_a_good_reply_has_each_header_once(self):
        """@tc TC-API05-001-J21"""
        c, _ = client()
        r = c.delete("/v1/faces/missing", headers={"X-API-Key": "good"})
        assert r.status_code == 404 and r.headers["X-RateLimit-Remaining"] == "3"
        ok = c.delete("/v1/faces/someone", headers={"X-API-Key": "good"})
        assert ok.status_code == 200 and len(ok.headers.get_list("x-ratelimit-limit")) == 1

    def test_no_key_means_no_limit_headers(self):
        """@tc TC-API05-001-S20"""
        c, _ = client()
        r = c.delete("/v1/faces/bad")
        assert r.status_code == 401 and "X-RateLimit-Limit" not in r.headers
