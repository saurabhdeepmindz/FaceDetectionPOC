"""
@file     tests/security/test_input_validation.py
@module   Input handling
@description
  Security test of the input checks: a wrong value in any field is refused with the standard error that names the field, and nothing is saved.
  In plain words: break each field of a request in every way its schema allows and see the same refusal each time.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_input_validation.py
@lld-synced v0.1
@status   built
@story    US-SEC01-005
@subtask  ST-SEC01-005-BE-07
@owasp   A03 AC-SEC-PLT-12
"""
import ast
import importlib
import uuid
from datetime import datetime
from pathlib import Path
from typing import Literal

import pytest
from fastapi import FastAPI
from pydantic import Field
from starlette.testclient import TestClient

from libs.common import StrictRequestModel
from tests.security.helpers.schema_negative_case_helper import SchemaNegativeCaseHelper
from tests.security.helpers.standard_error_check import problems

ROOT = Path(__file__).resolve().parents[2]
PRESENTERS = ("apps.admin_api.presenters.error_presenter", "apps.recognition_api.presenters.error_presenter")


class Address(StrictRequestModel):
    city: str = Field(min_length=2, max_length=30)
    zip_code: int = Field(ge=1000, le=99999)


class OrderBody(StrictRequestModel):
    name: str = Field(min_length=3, max_length=20)
    quantity: int = Field(ge=1, le=10)
    ratio: float = Field(ge=0, le=1)
    express: bool
    kind: Literal["standard", "gift"]
    order_id: uuid.UUID
    placed_at: datetime
    address: Address
    tags: list[str] = Field(default_factory=list, max_length=5)
    note: str = Field(default="", max_length=40)


def _app(presenter_module: str, saved: list) -> FastAPI:
    app = FastAPI()
    importlib.import_module(presenter_module).ErrorPresenter.register(app)

    @app.post("/orders")
    def create(body: OrderBody) -> dict:
        saved.append(body)  # stands for the service and the repository
        return {"ok": True}

    return app


@pytest.fixture(params=PRESENTERS)
def kit(request):
    saved: list = []
    return TestClient(_app(request.param, saved), raise_server_exceptions=False), saved


class TestInputValidation:
    """
    @class TestInputValidation
    @story US-SEC01-005
    @subtask ST-SEC01-005-BE-07
    @owasp A03 AC-SEC-PLT-12
    In plain words: wrong type, length, format, range, missing, unknown and control-character cases against the
    request base class and the standard error, on both apps.
    """

    @pytest.mark.security
    def test_bad_field_refused_and_nothing_saved(self, kit):
        """
        @tc TC-SEC01-005-S01
        @story US-SEC01-005
        @ac AC-SEC01-005-01
        In plain words: every broken copy of a valid body is refused with 400 INVALID_REQUEST that names the field
        and the rule, never the value, and the save step is never reached.
        """
        client, saved = kit
        helper = SchemaNegativeCaseHelper()
        schema = OrderBody.model_json_schema()
        good = client.post("/orders", json=helper.valid_body(schema))
        assert good.status_code == 200 and len(saved) == 1, good.text
        saved.clear()
        cases = helper.cases_for(schema)
        assert len(cases) >= 40
        for case in cases:
            response = client.post("/orders", json=case.body)
            assert response.status_code == 400, f"{case.field}/{case.label}: {response.status_code} {response.text}"
            error = response.json()["error"]
            assert error["code"] == "INVALID_REQUEST", f"{case.field}/{case.label}"
            top = case.field.split(".")[0] if case.label != "unknown_field" else "unexpected_field"
            names = [f["field"] for f in error["fields"]]
            assert any(n == top or n.startswith((top + ".", top + "[")) for n in names), f"{case.field}/{case.label}: {names}"
            assert all(set(f) == {"field", "rule"} for f in error["fields"])
            bad = str(case.bad_value)
            if len(bad) >= 6 and case.label != "too_long":
                assert bad not in response.text, f"{case.field}/{case.label}: the value came back"
            sent = [bad] if len(bad) >= 6 else []
            assert problems(response.status_code, response.headers["content-type"], response.json(), response.text, sent) == []
        assert saved == [], "a refused request reached the save step"

    @pytest.mark.security
    def test_a_refused_request_gives_the_same_shape_on_both_apps(self):
        """
        @tc TC-SEC01-005-S01
        @story US-SEC01-005
        @ac AC-SEC01-005-01
        """
        answers = []
        for module in PRESENTERS:
            client = TestClient(_app(module, []), raise_server_exceptions=False)
            response = client.post("/orders", json={"name": "x"})
            body = response.json()
            answers.append((response.status_code, body["error"]["code"], body["error"]["message"], body["error"]["fields"]))
        assert answers[0] == answers[1]
        assert answers[0][0] == 400 and answers[0][3]

    @pytest.mark.security
    def test_a_body_that_is_not_json_or_not_an_object_is_refused(self, kit):
        """
        @tc TC-SEC01-005-S01
        @story US-SEC01-005
        @ac AC-SEC01-005-01
        """
        client, saved = kit
        for raw in (b"not json", b"[1,2,3]", b'"text"', b"null", b"{", b""):
            response = client.post("/orders", content=raw, headers={"content-type": "application/json"})
            assert response.status_code == 400 and response.json()["error"]["code"] == "INVALID_REQUEST", raw
        assert saved == []

    @pytest.mark.security
    def test_every_request_schema_of_the_apps_extends_the_strict_base(self):
        """
        @tc TC-SEC01-005-S01
        @story US-SEC01-005
        @ac AC-SEC01-005-01
        In plain words: a schema file of an app that defines a model must build on StrictRequestModel (a plain
        BaseModel would accept unknown fields). Skeleton files are left out until they are built.
        """
        wrong = []
        for path in sorted((ROOT / "apps").glob("*/schemas/**/*.py")):
            text = path.read_text(encoding="utf-8")
            if "@status   pseudo" in text[:1500] or path.name.startswith("test_"):
                continue
            for node in ast.walk(ast.parse(text)):
                if isinstance(node, ast.ClassDef) and node.bases:
                    bases = {b.id if isinstance(b, ast.Name) else getattr(b, "attr", "") for b in node.bases}
                    if "BaseModel" in bases:
                        wrong.append(f"{path.relative_to(ROOT)}::{node.name}")
        assert wrong == [], f"request schemas that do not extend StrictRequestModel: {wrong}"

    def test_the_helper_makes_every_kind_of_broken_body(self):
        """
        @tc -
        @story US-SEC01-005
        In plain words: supporting test of the helper itself (no TC id).
        """
        cases = SchemaNegativeCaseHelper().cases_for(OrderBody.model_json_schema())
        labels = {c.label for c in cases}
        assert {"wrong_type", "too_long", "too_short", "bad_format", "below_range", "above_range", "missing_required",
                "unknown_field", "control_character", "not_in_list", "too_many_items"} <= labels
        assert {"address.city", "address.zip_code"} <= {c.field for c in cases}
        for case in cases:
            assert case.body != SchemaNegativeCaseHelper().valid_body(OrderBody.model_json_schema()) or case.label == "missing_required"
