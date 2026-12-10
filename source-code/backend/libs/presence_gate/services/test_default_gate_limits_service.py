"""
@file     libs/presence_gate/services/test_default_gate_limits_service.py
@module   Device API: presence gate
@description
  Tests of DefaultGateLimitsService.
  In plain words: no overrides for any tenant or group, so the platform defaults apply.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API04-005
@subtask  ST-API04-005-BE-07
"""
from libs.presence_gate import DefaultGateLimitsService, PresenceLimitsPolicy


class TestDefaultGateLimitsService:
    def test_it_gives_no_overrides_and_the_policy_resolves_the_platform_defaults(self):
        """@tc TC-API04-005-P30"""
        reader = DefaultGateLimitsService()
        assert dict(reader.read("t-1", None)) == {} and dict(reader.read("t-1", "site-1")) == {}
        assert PresenceLimitsPolicy().resolve(reader.read("t-1", None), "verify").min_height_pct == PresenceLimitsPolicy().standard().min_height_pct
