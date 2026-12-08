"""
@file     apps/recognition_api/runtime/test_real_wiring.py
@module   Platform runtime
@description  create_app refuses production with stand-ins, installs the real limiter and tenant gate from settings, and lists the gaps.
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

from apps.recognition_api.main import create_app
from apps.recognition_api.runtime import StartupRefused
from config.security_settings import SecuritySettings
from libs.tenants import TenantGateService

REAL = {"database_url": "postgresql+asyncpg://u:p@localhost/x", "redis_url": "redis://localhost:6379/0", "audit_hmac_key": "k" * 32}


class TestRealWiring:
    def test_production_with_stand_ins_does_not_start(self):
        """@tc TC-API01-011-S01"""
        with pytest.raises(StartupRefused):
            create_app(SecuritySettings(environment="production", pipeline_stand_ins=True, **REAL))

    def test_real_settings_install_limiter_and_tenant_gate(self):
        """@tc TC-API01-011-P01"""
        app = create_app(SecuritySettings(environment="test", pipeline_stand_ins=False, **REAL))
        assert isinstance(app.state.tenant_gate, TenantGateService) and app.state.rate_limiter is not None
        assert all(hasattr(app.state, n) for n in ("enroll_guard", "verify_guard", "identify_guard", "liveness_guard", "inspect_guard", "challenge_guard"))
        assert app.state.check_log is not None
        assert "pipelines (OpenCV, embedder, live person)" in app.state.wiring_gaps

    def test_stand_in_mode_installs_no_real_parts(self):
        """@tc TC-API01-011-P01"""
        app = create_app(SecuritySettings(environment="development", pipeline_stand_ins=True))
        assert not hasattr(app.state, "tenant_gate") and app.state.profile.stand_ins
