"""
@file     libs/accounts/services/test_flow_value_service.py
@module   Session and credentials
@description
  Unit tests of the flow value.
  In plain words: issue, read, end and the held secret; the cache never holds the value itself.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/test_flow_value_service.py
@lld-synced v0.1
@status   built
@story    US-LGN01-007
@subtask  ST-LGN01-007-BE-05
@contract C-LGN01-06
"""
import uuid

from libs.accounts.services.flow_value_service import FLOW_TTL_SECONDS, FlowValueService
from libs.cache import InMemoryCacheStore
from libs.common import SecureTokenService

LINK, USER = uuid.uuid4(), uuid.uuid4()


class TestFlowValueService:
    """
    @class TestFlowValueService
    @story US-LGN01-007
    @subtask ST-LGN01-007-BE-05
    In plain words: the unit tests of the flow value.
    """

    def _svc(self):
        store = InMemoryCacheStore()
        return FlowValueService(store, SecureTokenService()), store

    def test_issue_then_read_gives_who_and_what_for(self):
        """@tc TC-LGN01-007-J01"""
        svc, _ = self._svc()
        value = svc.issue(LINK, USER, "invitation")
        assert svc.read(value) == {"link": str(LINK), "user": str(USER), "purpose": "invitation"}

    def test_each_value_is_new_and_long(self):
        """@tc TC-LGN01-007-P01"""
        svc, _ = self._svc()
        assert svc.issue(LINK, USER, "reset") != svc.issue(LINK, USER, "reset") and len(svc.issue(LINK, USER, "reset")) >= 43

    def test_the_cache_does_not_hold_the_value(self):
        """@tc TC-LGN01-007-S01"""
        svc, store = self._svc()
        value = svc.issue(LINK, USER, "invitation")
        svc.hold_pending_secret(value, "SECRETBASE32")
        assert store._data and all(value not in key and value not in held for key, (held, _) in store._data.items())

    def test_end_stops_the_value_and_its_secret(self):
        """@tc TC-LGN01-007-J02"""
        svc, _ = self._svc()
        value = svc.issue(LINK, USER, "mfa_reset")
        assert svc.hold_pending_secret(value, "S3") and svc.pending_secret(value) == "S3"
        svc.end(value)
        assert svc.read(value) is None and svc.pending_secret(value) is None

    def test_a_value_of_the_wrong_form_or_unknown_reads_as_nothing(self):
        """@tc TC-LGN01-007-P02"""
        svc, _ = self._svc()
        for bad in (None, 5, "", "short", "A" * 43, "x/" * 30):
            assert svc.read(bad) is None
            assert svc.hold_pending_secret(bad, "s") is False
        svc.end(None)

    def test_the_value_lives_fifteen_minutes(self):
        """@tc TC-LGN01-007-J01"""
        assert FLOW_TTL_SECONDS == 900
