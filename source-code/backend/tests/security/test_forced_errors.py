"""
@file     tests/security/test_forced_errors.py
@module   Error handling
@description
  forced error in guard, schema, rule, repository, dependency.
  In plain words: an error is forced at each layer of a real app; every answer is the standard failure
  body and shows no stack, query, path or library name.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_forced_errors.py
@lld-synced v0.1
@status   built
@story    US-SEC01-026
@subtask  ST-SEC01-026-BE-06
@contract C-SEC01-01
"""
import pytest
from fastapi import APIRouter, Depends, FastAPI
from pydantic import BaseModel, Field
from sqlalchemy.exc import SQLAlchemyError
from starlette.testclient import TestClient

from config.security_settings import SecuritySettings
from libs.common import (
    ConflictException,
    ForbiddenException,
    OutsideCallService,
    OutsideSystemException,
    UnauthorizedException,
)
from tests.security.helpers.standard_error_check import problems, skip_unless_apps

LAYERS = ["guard", "schema", "rule", "repository", "dependency"]
QUERY_TEXT = "secret_probe_value_7431"
SQL_TEXT = "SELECT password_hash FROM users WHERE email = 'a@example.test'"
PATH_TEXT = "C:\\app\\libs\\accounts\\repositories\\user_repository.py"


class _Body(BaseModel):
    """A strict body for the schema probe."""

    count: int = Field(ge=1, le=10)


def _guard() -> None:
    raise UnauthorizedException(reason=f"bad credential seen in {PATH_TEXT}")


def _forbidden() -> None:
    raise ForbiddenException()


def _dependency() -> None:
    """A real outside call that always fails with inner detail; the wrapper turns it into the 503."""
    def failing() -> None:
        raise OutsideSystemException(f"connection to internal-host.example:5432 refused ({PATH_TEXT})", 503)

    OutsideCallService(SecuritySettings(), sleep=lambda seconds: None).call("forced-dependency", failing)


def _probe_router() -> APIRouter:
    router = APIRouter(prefix="/__forced_errors__")

    @router.get("/guard")
    def guard(_: None = Depends(_guard)) -> dict:
        return {}

    @router.get("/forbidden")
    def forbidden(_: None = Depends(_forbidden)) -> dict:
        return {}

    @router.post("/schema")
    def schema(body: _Body) -> dict:
        return {"count": body.count}

    @router.get("/rule")
    def rule() -> dict:
        raise ConflictException("fixed hint")

    @router.get("/repository")
    def repository() -> dict:
        raise SQLAlchemyError(f"(asyncpg.exceptions.PostgresError) {SQL_TEXT} at {PATH_TEXT}")

    @router.get("/dependency")
    def dependency(_: None = Depends(_dependency)) -> dict:
        return {}

    return router


def _force(client: TestClient, layer: str):
    base = "/__forced_errors__"
    if layer == "schema":
        return client.post(f"{base}/schema?probe={QUERY_TEXT}", json={"count": "not-a-number", "extra": SQL_TEXT})
    return client.get(f"{base}/{layer}?probe={QUERY_TEXT}")


@pytest.fixture(params=LAYERS)
def layer(request) -> str:
    return request.param


class TestForcedErrors:
    """
    @class TestForcedErrors
    @story US-SEC01-026
    @subtask ST-SEC01-026-BE-06
    @owasp A05 AC-SEC-PLT-28
    In plain words: a forced error at each layer of the real apps gives only the standard failure body.
    """

    @pytest.mark.security
    def test_no_stack_query_path_or_library_name(self, layer):
        """
        @tc TC-SEC01-026-S01
        @story US-SEC01-026
        @ac AC-SEC01-026-01
        In plain words: a failure forced in the guard, the body check, a business rule, the repository
        or an outside dependency answers with the standard failure body and nothing that names the
        stack, the query, a file path, the SQL or a library.
        """
        for name, app in skip_unless_apps():
            assert isinstance(app, FastAPI)
            app.include_router(_probe_router())
            client = TestClient(app, raise_server_exceptions=False)
            response = _force(client, layer)
            found = problems(response.status_code, response.headers.get("content-type", ""),
                             _json(response), response.text, [QUERY_TEXT, SQL_TEXT, PATH_TEXT, "internal-host"])
            assert found == [], f"{name} / {layer}: {found}"
            assert response.status_code == _EXPECTED[layer], f"{name} / {layer}: {response.status_code}"


_EXPECTED = {"guard": 401, "schema": 400, "rule": 409, "repository": 500, "dependency": 503}


def _json(response):
    try:
        return response.json()
    except ValueError:
        return None
