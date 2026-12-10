"""
@file     apps.admin_api.routers.platform_models/test_models_router.py
@module   Platform models and parameters
@description
  Tests of the models and parameters route.
  In plain words: both platform roles read it, a tenant person is refused, the answer lists four models and the parameter groups, and the model list matches the files and manifest the platform fetches.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT05-001
@subtask  ST-PLT05-001-BE-04
"""
import ast
import asyncio
import json
import uuid
from pathlib import Path

import httpx
from fastapi import FastAPI, Request

from apps.admin_api.composition.models_composition import ModelsComposition
from apps.admin_api.presenters.error_presenter import ErrorPresenter
from config.security_settings import SecuritySettings
from libs.common import Principal, RoleCode, UnauthorizedException
from libs.ml_runtime.services.model_catalogue_service import MODELS

BACKEND = Path(__file__).resolve().parents[4]


async def principal_of(request: Request) -> Principal:
    code = request.headers.get("X-Test-Role")
    if code is None:
        raise UnauthorizedException("no session")
    return Principal(kind="user", subject_id="u-1", tenant_id=str(uuid.uuid4()) if int(code) >= 20000 else None, role=RoleCode(int(code)))


def call(role, stand_ins=False):
    app = FastAPI()
    ErrorPresenter.register(app)
    for router in ModelsComposition(SecuritySettings(pipeline_stand_ins=stand_ins), principal_of).routers():
        app.include_router(router)

    async def go():
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://testserver") as c:
            return await c.get("/admin/v1/platform/models", headers={} if role is None else {"X-Test-Role": str(int(role))})

    return asyncio.run(go())


class TestModelsRoute:
    def test_both_platform_roles_read_the_models_and_parameters(self):
        """@tc TC-PLT05-001-J01"""
        for role in (RoleCode.PLATFORM_SUPER_ADMIN, RoleCode.PLATFORM_SUPPORT):
            r = call(role)
            body = r.json()
            assert r.status_code == 200 and r.headers["cache-control"] == "no-store"
            assert body["mode"] == "real" and [m["name"] for m in body["models"]][0] == "YuNet" and len(body["models"]) == 4
            titles = [g["title"] for g in body["groups"]]
            assert titles == ["Match", "Picture gate (checks and identify)", "Enrolment quality", "Live-person check", "Pictures"]
            match = {i["name"]: i["value"] for i in body["groups"][0]["items"]}
            assert match["Default match threshold"] == 0.42 and match["Lowest threshold allowed"] == 0.30

    def test_the_mode_follows_the_stand_in_switch(self):
        """@tc TC-PLT05-001-J02"""
        assert call(RoleCode.PLATFORM_SUPPORT, stand_ins=True).json()["mode"] == "stand_in"

    def test_no_session_is_401_and_a_tenant_person_403(self):
        """@tc TC-PLT05-001-S01"""
        assert call(None).status_code == 401
        assert call(RoleCode.TENANT_ADMIN).status_code == 403 and call(RoleCode.VIEWER).status_code == 403

    def test_no_secret_or_path_is_in_the_answer(self):
        """@tc TC-PLT05-001-S02"""
        text = json.dumps(call(RoleCode.PLATFORM_SUPER_ADMIN).json()).lower()
        assert "password" not in text and "secret" not in text and "/app/" not in text and "models/" not in text

    def test_the_catalogue_matches_the_manifest_of_the_pc_setup_and_the_image_build(self):
        """@tc TC-PLT05-001-P01"""
        manifest = json.loads((BACKEND.parent / "models" / "models.manifest.json").read_text(encoding="utf-8"))
        listed = {m["file"]: m["sha256"] for m in manifest["models"]}
        assert {m["file"]: m["sha256"] for m in MODELS} == listed
        tree = ast.parse((BACKEND / "models" / "fetch_models.py").read_text(encoding="utf-8"))
        built = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "SHA256")
        assert built == listed
