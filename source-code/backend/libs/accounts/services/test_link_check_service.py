"""
@file     libs/accounts/services/test_link_check_service.py
@module   Session and credentials
@description
  Unit tests of the link check.
  In plain words: an open link passes; every other case is the same refusal; the source is limited.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/test_link_check_service.py
@lld-synced v0.1
@status   built
@story    US-LGN01-007
@subtask  ST-LGN01-007-BE-04
@contract C-LGN01-06
@owasp   A07 AC-SEC-LGN-01-07
"""
import asyncio

import pytest

from libs.accounts import AuthLinkPurpose, LinkCheckService, LinkInvalidException
from libs.accounts.services.link_check_service import CHECKS_PER_MINUTE
from libs.cache import RateLimitedException
from tests.api.link_app_kit import LinkKit


def _service(kit):
    return LinkCheckService(kit.links, kit._person, kit.flow, __import__("libs.cache", fromlist=["RateLimitService"]).RateLimitService(kit.store), kit.clock)


def _check(kit, token, source="1.2.3.4"):
    return asyncio.run(_service(kit).check_link(token, source))


class TestLinkCheckService:
    """
    @class TestLinkCheckService
    @story US-LGN01-007
    @subtask ST-LGN01-007-BE-04
    @owasp A07 AC-SEC-LGN-01-07
    In plain words: the unit tests of the link check.
    """

    @pytest.mark.parametrize("purpose, step", [("invitation", "set_password"), ("reset", "set_password")])
    def test_an_open_link_gives_purpose_step_and_a_live_flow_value(self, purpose, step):
        """@tc TC-LGN01-007-J02"""
        kit = LinkKit()
        result = _check(kit, kit.issue(purpose))
        assert (result.purpose, result.next_step) == (purpose, step)
        assert kit.flow.read(result.flow_value)["purpose"] == purpose

    def test_next_step_by_purpose(self):
        """@tc TC-LGN01-007-J02"""
        assert LinkCheckService.next_step_for(AuthLinkPurpose.SECOND_FACTOR_RESET) == "set_up_app"
        assert LinkCheckService.next_step_for(AuthLinkPurpose.BOTH) == "set_password"

    def test_used_cancelled_expired_unknown_and_malformed_are_one_refusal(self):
        """@tc TC-LGN01-007-P02"""
        kit = LinkKit()
        used, cancelled, expired = kit.issue(), None, None
        row = kit.raw_row()[0]
        row.used_at = kit.clock.now_utc()
        cancelled = kit.issue()          # cancels nothing open (the first is used) ...
        expired = kit.issue()            # ... and this one cancels `cancelled`
        kit.clock.advance(days=8)
        for token in (used, cancelled, expired, "A" * 43, "short", None, 12):
            with pytest.raises(LinkInvalidException) as caught:
                _check(kit, token)
            assert caught.value.http_status == 410

    def test_a_removed_person_is_refused_like_a_bad_link(self):
        """@tc TC-LGN01-007-P02"""
        kit = LinkKit(person_there=False)
        with pytest.raises(LinkInvalidException):
            _check(kit, kit.issue())

    def test_checking_changes_nothing_in_the_link(self):
        """@tc TC-LGN01-007-S01"""
        kit = LinkKit()
        token = kit.issue()
        before = [(r.used_at, r.cancelled_at) for r in kit.raw_row()]
        _check(kit, token)
        _check(kit, token)
        assert [(r.used_at, r.cancelled_at) for r in kit.raw_row()] == before == [(None, None)]

    def test_one_source_is_limited_and_another_is_not(self):
        """@tc TC-LGN01-007-P01"""
        kit = LinkKit()
        service, token = _service(kit), kit.issue()
        for _ in range(CHECKS_PER_MINUTE):
            asyncio.run(service.check_link(token, "9.9.9.9"))
        with pytest.raises(RateLimitedException):
            asyncio.run(service.check_link(token, "9.9.9.9"))
        assert asyncio.run(service.check_link(token, "8.8.8.8"))

    def test_an_odd_source_text_still_gets_a_bucket(self):
        """@tc TC-LGN01-007-P01"""
        kit = LinkKit()
        assert _check(kit, kit.issue(), source="::1 weird/\n source")
