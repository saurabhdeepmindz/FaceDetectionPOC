"""
@file     tests/api/test_link_check_api.py
@module   Session and credentials
@description
  API tests of the link check.
  In plain words: an open link, the same refusal for every bad one, newer link cancels older, hash only, the source limit, removed person, bad body.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/api/test_link_check_api.py
@lld-synced v0.1
@status   built
@story    US-LGN01-007
@subtask  ST-LGN01-007-BE-11
@contract C-LGN01-06
@owasp   A07 AC-SEC-LGN-01-07
"""
import hashlib

from libs.accounts.services.link_check_service import CHECKS_PER_MINUTE
from tests.api.link_app_kit import LinkKit


class TestLinkCheckApi:
    """
    @class TestLinkCheckApi
    @story US-LGN01-007
    @subtask ST-LGN01-007-BE-11
    In plain words: the link check through the real route with stand-in storage.
    """

    def test_open_link_gives_purpose(self):
        """@tc TC-LGN01-007-P01"""
        kit = LinkKit()
        for purpose in ("invitation", "reset"):
            r = kit.check(kit.issue(purpose))
            assert r.status_code == 200 and r.json()["purpose"] == purpose and r.json()["next_step"] == "set_password"

    def test_used_expired_cancelled_same_answer(self):
        """@tc TC-LGN01-007-P02"""
        kit = LinkKit()
        used = kit.issue()
        kit.raw_row()[0].used_at = kit.clock.now_utc()
        cancelled = kit.issue()
        expired = kit.issue()        # cancels the one before
        kit.clock.advance(days=8)
        answers = [kit.check(t) for t in (used, cancelled, expired, "Z" * 43)]
        assert {a.status_code for a in answers} == {410}
        assert len({a.text.replace(a.json()["request_id"], "") for a in answers}) == 1
        assert answers[0].json()["error"]["code"] == "LINK_INVALID"

    def test_newer_link_cancels_older(self):
        """@tc TC-LGN01-007-P01"""
        kit = LinkKit()
        old, new = kit.issue(), kit.issue()
        assert kit.check(old).status_code == 410 and kit.check(new).status_code == 200

    def test_value_stored_as_hash(self):
        """@tc TC-LGN01-007-P02"""
        kit = LinkKit()
        token = kit.issue()
        r = kit.check(token)
        value = r.headers["set-cookie"].split("=", 1)[1].split(";", 1)[0]
        assert kit.raw_row()[0].token_hash == hashlib.sha256(token.encode()).hexdigest() != token
        assert all(token not in k and value not in k for k in kit.store._data)

    def test_guessing_rate_limited(self):
        """@tc TC-LGN01-007-P01"""
        kit = LinkKit()
        statuses = [kit.check("G" * 43).status_code for _ in range(CHECKS_PER_MINUTE + 1)]
        assert statuses[:CHECKS_PER_MINUTE] == [410] * CHECKS_PER_MINUTE and statuses[-1] == 429

    def test_removed_user_refused(self):
        """@tc TC-LGN01-007-P02"""
        kit = LinkKit(person_there=False)
        assert kit.check(kit.issue()).status_code == 410

    def test_bad_token_400(self):
        """@tc TC-LGN01-007-P01"""
        kit = LinkKit()
        for body in ({"token": "short"}, {"token": 5}, {}, {"token": "A" * 43, "x": 1}, {"token": "A" * 42 + "\n"}):
            r = kit.check(None, body=body)
            assert r.status_code == 400 and r.json()["error"]["code"] == "INVALID_REQUEST"
