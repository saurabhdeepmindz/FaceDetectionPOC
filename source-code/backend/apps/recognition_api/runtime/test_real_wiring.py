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
        assert app.state.wiring_gaps == []  # R88: nothing from the saved values is left out
        assert app.state.pipelines.get_verify_pipeline() is not None  # R78: the real model parts are wired; a missing model file answers 503 on the call
        assert not hasattr(app.state, "stand_in_note")

    def test_real_settings_also_install_the_standalone_liveness_and_inspect_frame(self):
        """@tc TC-API03-001-P30 (R83: the two standalone routes are wired)"""
        app = create_app(SecuritySettings(environment="test", pipeline_stand_ins=False, **REAL))
        assert app.state.pipelines.get_liveness_pipeline() is not None and app.state.inspect_frame is not None
        assert app.state.wiring_gaps == []

    def test_stand_in_mode_installs_the_liveness_pipeline_but_no_inspect_frame(self):
        """@tc TC-API03-001-P31"""
        app = create_app(SecuritySettings(environment="development", pipeline_stand_ins=True, **REAL))
        assert app.state.pipelines.get_liveness_pipeline() is not None and not hasattr(app.state, "inspect_frame")

    def test_stand_in_parts_with_a_database_install_the_pipelines(self):
        """@tc TC-API01-011-P02 (R77: stand-in model parts on the real database)"""
        app = create_app(SecuritySettings(environment="development", pipeline_stand_ins=True, **REAL))
        pipelines = app.state.pipelines
        assert pipelines.get_enrollment_pipeline() is not None and pipelines.get_verify_pipeline() is not None and pipelines.get_identify_pipeline() is not None
        assert app.state.challenges is not None and "never a real face" in app.state.stand_in_note

    def test_stand_in_mode_installs_no_real_parts(self):
        """@tc TC-API01-011-P01"""
        app = create_app(SecuritySettings(environment="development", pipeline_stand_ins=True))
        assert not hasattr(app.state, "tenant_gate") and app.state.profile.stand_ins
