"""
@file     libs/accounts/services/test_auth_settings_service.py
@module   Input handling
@description
  Tests of AuthSettingsService.
  In plain words: defaults, ranges, change audited once, no row when nothing changed.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-005
@subtask  ST-LGN01-005-BE-02
@contract -
"""
import asyncio

import pytest

from libs.accounts.services.auth_settings_service import AuthSettingsService
from libs.audit import AuditAction, InMemoryAuditWriter
from libs.common import InvalidRequestException


class MemoryStore:
    def __init__(self, values=None):
        self.values = values

    async def read(self):
        return self.values

    async def write(self, values, actor=None):
        self.values = {**(self.values or {}), **values}


def _kit(values=None):
    audit = InMemoryAuditWriter()
    return AuthSettingsService(MemoryStore(values), audit), audit


class TestAuthSettingsService:
    def test_defaults_are_five_and_fifteen(self):
        """@tc TC-LGN01-005-P01"""
        svc, _ = _kit()
        assert asyncio.run(svc.current()) == {"lock_limit": 5, "idle_minutes": 15}

    def test_a_change_is_stored_and_audited_once(self):
        """@tc TC-LGN01-005-P01"""
        svc, audit = _kit()
        done = asyncio.run(svc.record_if_changed("owner", {"lock_limit": 7}))
        assert done == {"lock_limit": {"old": 5, "new": 7}} and asyncio.run(svc.current())["lock_limit"] == 7
        assert len(audit.entries) == 1 and audit.entries[0]["action"] == AuditAction.ADMIN_ACTION

    def test_same_value_writes_no_audit_row(self):
        """@tc TC-LGN01-005-P01"""
        svc, audit = _kit()
        assert asyncio.run(svc.record_if_changed("owner", {"lock_limit": 5})) == {} and audit.entries == []

    @pytest.mark.parametrize("bad", [{"lock_limit": 2}, {"lock_limit": 21}, {"idle_minutes": 4}, {"idle_minutes": 61},
                                     {"lock_limit": "5"}, {"lock_limit": True}, {"other": 1}])
    def test_out_of_range_or_unknown_is_refused_and_nothing_stored(self, bad):
        """@tc TC-LGN01-005-P02"""
        svc, audit = _kit()
        with pytest.raises(InvalidRequestException):
            asyncio.run(svc.record_if_changed("owner", bad))
        assert audit.entries == [] and asyncio.run(svc.current()) == {"lock_limit": 5, "idle_minutes": 15}

    def test_a_bad_stored_value_falls_back_to_the_default(self):
        """@tc TC-LGN01-005-P02"""
        svc, _ = _kit({"lock_limit": 999, "idle_minutes": 30})
        assert asyncio.run(svc.current()) == {"lock_limit": 5, "idle_minutes": 30}
