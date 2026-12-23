"""
@file     apps/admin_api/composition/test_enrolment_composition.py
@module   Admin API
@description
  Tests of the console enrolment pipeline wiring (single-photo and bulk upload).
  In plain words: real models wire the pipeline and warm-up; missing models fail closed (None); dev stand-ins wire the stand-in pipeline; production never enables stand-ins; seed and unlock scripts forward database TLS settings.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN03-001, US-TEN03-004
@subtask  ST-TEN03-001-BE-06
"""
import asyncio
import base64
import json

from apps.admin_api.composition.enrolment_composition import MODEL_FILES, EnrolmentComposition
from apps.admin_api.main import create_app
from config.models import ModelSettings
from config.security_settings import SecuritySettings
from libs.pipeline import EnrollmentPipelineService
from scripts import seed_platform_admin, unlock_super_admin


def _dummy_factory():
    return None


class TestEnrolmentComposition:
    def test_fails_closed_when_model_files_are_missing(self, tmp_path):
        settings = SecuritySettings(environment="production", pipeline_stand_ins=False)
        pipeline, warm_up = EnrolmentComposition(settings, _dummy_factory, models=ModelSettings(model_dir=str(tmp_path))).build()
        assert pipeline is None and warm_up is None

    def test_wires_real_pipeline_when_all_models_and_manifest_exist(self, tmp_path):
        for name in MODEL_FILES:
            (tmp_path / name).write_bytes(b"placeholder")
        (tmp_path / "models.manifest.json").write_text(json.dumps({"models": []}), encoding="utf-8")
        settings = SecuritySettings(environment="production", pipeline_stand_ins=False)
        pipeline, warm_up = EnrolmentComposition(settings, _dummy_factory, models=ModelSettings(model_dir=str(tmp_path))).build()
        assert isinstance(pipeline, EnrollmentPipelineService)
        assert callable(warm_up)

    def test_wires_stand_in_pipeline_outside_production_only(self, tmp_path):
        dev = SecuritySettings(environment="development", pipeline_stand_ins=True)
        pipeline, warm_up = EnrolmentComposition(dev, _dummy_factory, models=ModelSettings(model_dir=str(tmp_path))).build()
        assert isinstance(pipeline, EnrollmentPipelineService)
        assert warm_up is None

        prod = SecuritySettings(environment="production", pipeline_stand_ins=True)
        p_prod, w_prod = EnrolmentComposition(prod, _dummy_factory, models=ModelSettings(model_dir=str(tmp_path))).build()
        assert p_prod is None and w_prod is None

    def test_create_app_sets_enrolment_pipeline_when_stand_ins_enabled(self):
        settings = SecuritySettings(environment="development", pipeline_stand_ins=True, audit_hmac_key="a" * 40, secret_cipher_key=base64.urlsafe_b64encode(bytes(range(32))).decode())
        app = create_app(settings=settings, factory=_dummy_factory)
        assert isinstance(getattr(app.state, "enrolment_pipeline", None), EnrollmentPipelineService)

    def test_seed_and_unlock_scripts_pass_tls_settings_to_session_factory(self, monkeypatch):
        seen: list[tuple[str, str | None, str | None]] = []

        def fake_factory(url, ssl_mode=None, ca_file=None):
            seen.append((url, ssl_mode, ca_file))
            raise RuntimeError("stop-after-factory")

        monkeypatch.setattr(seed_platform_admin, "create_session_factory", fake_factory)
        monkeypatch.setattr(unlock_super_admin, "create_session_factory", fake_factory)
        url = "postgresql+asyncpg://fdapi_platform:test-only-pw@db:5432/fdapi"
        settings = SecuritySettings(
            environment="production",
            platform_database_url=url,
            database_ssl_mode="verify-full",
            tls_ca_file="/certs/ca.pem",
        )
        for coro in (seed_platform_admin.seed(settings, "admin@example.org"), unlock_super_admin.unlock(settings, "admin@example.org")):
            try:
                asyncio.run(coro)
            except RuntimeError as exc:
                assert str(exc) == "stop-after-factory"
        assert seen == [
            (url, "verify-full", "/certs/ca.pem"),
            (url, "verify-full", "/certs/ca.pem"),
        ]
