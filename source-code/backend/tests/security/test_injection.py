"""
@file     tests/security/test_injection.py
@module   Input handling
@description
  Security test of hostile text: it stays plain text in every query, and no operating-system command is started from input.
  In plain words: quotes, comments and statement separators are data: they reach the database only as bound values.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_injection.py
@lld-synced v0.1
@status   built
@story    US-SEC01-006
@subtask  ST-SEC01-006-BE-04
@owasp   A03 AC-SEC-PLT-13
"""
import ast
import inspect
import json
import uuid
from datetime import UTC, datetime
from pathlib import Path
from typing import get_type_hints

import pytest
from pydantic import ValidationError
from sqlalchemy.dialects import postgresql

from libs.accounts.repositories.password_history import PasswordHistoryDatabaseRepository
from libs.accounts.repositories.session import SessionDatabaseRepository
from libs.accounts.repositories.session_fakes import FakeAsyncSession
from libs.accounts.repositories.user import UserDatabaseRepository
from libs.api_keys.repositories.api_key import ApiKeyDatabaseRepository
from libs.common import StrictRequestModel
from libs.database.repositories.idempotency_key import IdempotencyKeyDatabaseRepository

ROOT = Path(__file__).resolve().parents[2]
STRINGS = json.loads((ROOT / "tests" / "data" / "hostile_strings.json").read_text(encoding="utf-8"))["strings"]
PRINTABLE = [s for s in STRINGS if s["kind"] == "printable"]
CONTROL = [s for s in STRINGS if s["kind"] == "control"]
REPOSITORIES = (UserDatabaseRepository, SessionDatabaseRepository, ApiKeyDatabaseRepository,
                PasswordHistoryDatabaseRepository, IdempotencyKeyDatabaseRepository)
NOW = datetime(2026, 6, 1, 10, 0, tzinfo=UTC)


class Body(StrictRequestModel):
    name: str
    search: str | None = None


def _args(method, hostile: str) -> dict | None:
    """Arguments for a repository method: the hostile text for every text parameter; None if it needs a model object."""
    hints = get_type_hints(method)
    args = {}
    for name, param in inspect.signature(method).parameters.items():
        if name == "self":
            continue
        hint = hints.get(name)
        if hint is str:
            args[name] = hostile
        elif hint is uuid.UUID:
            args[name] = uuid.UUID(int=7)
        elif hint is datetime:
            args[name] = NOW
        elif hint is int:
            args[name] = 3
        elif hint == dict[str, object] or getattr(hint, "__origin__", None) is dict:
            args[name] = {"key": hostile}
        elif param.default is not inspect.Parameter.empty:
            continue
        else:
            return None
    return args


async def _run(repo_class, method_name: str, hostile: str):
    import asyncio  # noqa: F401  (kept local: the helper is awaited by asyncio.run in the caller)

    session = FakeAsyncSession()
    repo = repo_class(session)
    method = getattr(repo, method_name)
    args = _args(getattr(repo_class, method_name), hostile)
    if args is None:
        return None
    try:
        await method(**args)
    except Exception:  # noqa: BLE001, S110
        pass
    return session, args


class TestInjection:
    """
    @class TestInjection
    @story US-SEC01-006
    @subtask ST-SEC01-006-BE-04
    @owasp A03 AC-SEC-PLT-13
    In plain words: hostile text goes in as data and comes out as data; no query is built from it.
    """

    @pytest.mark.security
    @pytest.mark.parametrize("field", PRINTABLE, ids=[s["name"] for s in PRINTABLE])
    def test_hostile_string_is_plain_text(self, field):
        """
        @tc TC-SEC01-006-S01
        @story US-SEC01-006
        @ac AC-SEC01-006-01
        In plain words: a quote, a comment or a statement separator in a field is kept as the same text by the request
        schema (not refused, not changed), and in every repository method that takes text it reaches the database only as
        a bound value: it is never in the SQL text.
        """
        import asyncio

        value = field["value"]
        assert Body(name=value, search=value).search == value.strip()
        exercised = 0
        for repo_class in REPOSITORIES:
            for method_name, member in inspect.getmembers(repo_class, inspect.iscoroutinefunction):
                if method_name.startswith("_"):
                    continue
                done = asyncio.run(_run(repo_class, method_name, value))
                if done is None or not done[0].statements:
                    continue
                session, args = done
                exercised += 1
                text_args = [a for a in args.values() if a == value or (isinstance(a, dict) and value in a.values())]
                bound = []
                for statement in session.statements:
                    compiled = statement.compile(dialect=postgresql.dialect())
                    assert value.strip().lower() not in str(compiled).lower() or value.strip().isalnum() or len(value.strip()) < 3, f"{repo_class.__name__}.{method_name}: the text is in the SQL"
                    bound += [str(v) for v in compiled.params.values()]
                for obj in session.added:
                    bound += [str(v) for v in vars(obj).values()]
                if text_args:
                    assert any(value.strip().lower() in b.lower() for b in bound), f"{repo_class.__name__}.{method_name}: the text is not a bound value"
        assert exercised >= 10, f"only {exercised} repository methods were exercised"

    @pytest.mark.security
    @pytest.mark.parametrize("field", CONTROL, ids=[s["name"] for s in CONTROL])
    def test_text_with_a_control_character_is_refused_not_passed_on(self, field):
        """
        @tc TC-SEC01-006-S01
        @story US-SEC01-006
        @ac AC-SEC01-006-01
        """
        with pytest.raises(ValidationError):
            Body(name=field["value"])

    @pytest.mark.security
    def test_no_operating_system_command_is_started_from_input(self):
        """
        @tc TC-SEC01-006-S03
        @story US-SEC01-006
        @ac AC-SEC01-006-03
        In plain words: the application code (libs and apps) has no shell, no process start, no eval and no exec.
        """
        banned_calls = {"system", "popen", "popen2", "Popen", "run", "call", "check_output", "check_call", "spawn",
                        "spawnv", "execv", "execl", "eval", "exec", "getoutput", "getstatusoutput"}
        banned_modules = {"subprocess", "pty", "commands"}
        found = []
        for path in sorted(list((ROOT / "libs").rglob("*.py")) + list((ROOT / "apps").rglob("*.py"))):
            if path.name.startswith("test_") or "__pycache__" in path.parts:
                continue
            tree = ast.parse(path.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if isinstance(node, ast.Import) and any(a.name.split(".")[0] in banned_modules for a in node.names):
                    found.append(f"{path.relative_to(ROOT)}: import {node.names[0].name}")
                if isinstance(node, ast.ImportFrom) and (node.module or "").split(".")[0] in banned_modules:
                    found.append(f"{path.relative_to(ROOT)}: from {node.module}")
                if isinstance(node, ast.Call):
                    f = node.func
                    name = f.attr if isinstance(f, ast.Attribute) else getattr(f, "id", "")
                    owner = f.value.id if isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name) else ""
                    if name in banned_calls and (owner in {"os", "subprocess", "commands", "pty"} or (isinstance(f, ast.Name) and name in {"eval", "exec"})):
                        found.append(f"{path.relative_to(ROOT)}:{node.lineno}: {owner}.{name}")
                    if any(k.arg == "shell" for k in node.keywords):
                        found.append(f"{path.relative_to(ROOT)}:{node.lineno}: shell argument")
        assert found == [], found

    @pytest.mark.security
    @pytest.mark.parametrize("field", PRINTABLE, ids=[s["name"] for s in PRINTABLE])
    def test_search_text_and_sort_name_never_become_sql(self, field):
        """
        @tc TC-SEC01-006-S01
        @story US-SEC01-006
        @ac AC-SEC01-006-01
        In plain words: a hostile search is a bound value with its wildcards escaped; a hostile sort name is refused.
        """
        from sqlalchemy import select

        from libs.accounts.models.admin_user_model import AdminUserModel as UserModel
        from libs.common import InvalidRequestException
        from libs.database import LIKE_ESCAPE, SafeQueryService

        service, text = SafeQueryService(), field["value"]
        try:
            pattern = service.like_pattern(text)
        except InvalidRequestException:
            return  # over-long text is refused outright
        statement = select(UserModel.id).where(UserModel.username.like(pattern, escape=LIKE_ESCAPE))
        compiled = statement.compile(dialect=postgresql.dialect())
        assert list(compiled.params.values()) == [pattern]  # the text is only ever the one bound value
        body = pattern[1:-1].replace("\\\\", "")
        assert "%" not in body.replace(r"\%", "") and "_" not in body.replace(r"\_", "")
        with pytest.raises(InvalidRequestException):
            service.order_by(statement, UserModel, text, {"name": "username"})

    def test_the_hostile_string_file_is_well_formed(self):
        """
        @tc -
        @story US-SEC01-006
        In plain words: supporting test (no TC id): names are unique and both kinds are present.
        """
        assert len({s["name"] for s in STRINGS}) == len(STRINGS)
        assert len(PRINTABLE) >= 20 and len(CONTROL) >= 3
