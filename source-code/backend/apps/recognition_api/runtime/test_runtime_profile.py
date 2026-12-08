"""
@file     apps/recognition_api/runtime/test_runtime_profile.py
@module   Platform runtime
@description  Tests of the start-up profile: production refuses stand-ins and missing services; development allows stand-ins.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API01-011
@subtask  ST-API01-011-BE-06
"""
import pytest

from apps.recognition_api.runtime import RuntimeProfile, StartupRefused
from config.security_settings import SecuritySettings

REAL = {"database_url": "postgresql+asyncpg://u:p@db/x", "redis_url": "rediss://r", "audit_hmac_key": "k" * 32}


class TestRuntimeProfile:
    def test_production_with_stand_ins_refuses(self):
        """@tc TC-API01-011-S01"""
        with pytest.raises(StartupRefused) as e:
            RuntimeProfile.from_settings(SecuritySettings(environment="production", pipeline_stand_ins=True, **REAL))
        assert any("PIPELINE_STAND_INS" in r for r in e.value.reasons)

    def test_production_without_services_lists_every_reason(self):
        """@tc TC-API01-011-S01"""
        with pytest.raises(StartupRefused) as e:
            RuntimeProfile.from_settings(SecuritySettings(environment="production", pipeline_stand_ins=False))
        assert len(e.value.reasons) == 3

    def test_production_with_real_services_starts(self):
        """@tc TC-API01-011-P01"""
        p = RuntimeProfile.from_settings(SecuritySettings(environment="production", pipeline_stand_ins=False, **REAL))
        assert not p.stand_ins and p.database and p.redis

    def test_development_with_stand_ins_starts(self):
        """@tc TC-API01-011-P01"""
        p = RuntimeProfile.from_settings(SecuritySettings(environment="development", pipeline_stand_ins=True))
        assert p.stand_ins and not p.database
