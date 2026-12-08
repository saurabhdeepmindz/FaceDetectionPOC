"""
@file     tests/security/helpers/standard_error_check.py
@module   Security test set
@description
  Checks a response against the standard failure body (contract C-SEC01-01) and looks for anything
  that must never leave the server: stack lines, query text, file paths, library names, SQL.
  In plain words: one place that says what a good failure answer looks like, used by the forced-error
  test and the every-route test.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source none (helper of the cards ST-SEC01-026-BE-06 and ST-SEC01-028-IN-02)
@lld-synced v0.1
@status   built
@story    US-SEC01-026, US-SEC01-028
@subtask  ST-SEC01-026-BE-06
@contract C-SEC01-01
"""
import importlib
import re
from typing import Any

import pytest
from fastapi import FastAPI

APP_MODULES = ("apps.recognition_api.main", "apps.admin_api.main")
TOP_KEYS = {"request_id", "outcome", "data", "error"}
ERROR_KEYS = {"code", "message", "hint", "fields"}
# Anything here in a failure answer is a leak.
LEAKS = [
    (re.compile(r"Traceback|^\s*File \"|\bline \d+, in\b", re.MULTILINE), "stack trace"),
    (re.compile(r"(?i)\b(select|insert into|update|delete from)\b[^.]{0,80}\b(from|set|values|where)\b"), "SQL text"),
    (re.compile(r"(?i)[A-Za-z]:\\|\\\\|/(usr|app|home|var|etc|srv|opt|src)/|\.py\b|site-packages"), "file path"),
    (re.compile(r"(?i)sqlalchemy|asyncpg|psycopg|pydantic|starlette|fastapi|uvicorn|pgvector|onnxruntime|redis\.|"
                r"argon2|pyotp|alembic"), "library name"),
    (re.compile(r"(?i)internal-host|stand-in detail|postgres://|redis://|password=|secret="), "internal detail"),
]


def real_apps() -> list[tuple[str, FastAPI]]:
    """The two real apps by module name. An app whose `create_app` is still a skeleton is left out."""
    apps = []
    for module in APP_MODULES:
        try:
            apps.append((module, importlib.import_module(module).create_app()))
        except NotImplementedError:
            continue
    return apps


def skip_unless_apps() -> list[tuple[str, FastAPI]]:
    """Real apps, or a skip while both `create_app` are skeletons (the lead wires them at the end)."""
    apps = real_apps()
    if not apps:
        pytest.skip("apps/*/main.py create_app is still a skeleton (the lead wires the apps); runs then")
    return apps


def problems(status: int, content_type: str, body: Any, raw: str, sent: list[str]) -> list[str]:
    """Everything wrong with a failure answer; an empty list means it is the standard failure body."""
    found: list[str] = []
    if status < 400:
        return [f"not a failure status: {status}"]
    if "json" not in content_type:
        return [f"content type is not json: {content_type}"]
    error = body.get("error") if isinstance(body, dict) else None
    if not isinstance(error, dict):
        return ["body has no `error` object"]
    if set(body) - TOP_KEYS:
        found.append(f"unexpected top-level keys: {sorted(set(body) - TOP_KEYS)}")
    if not (isinstance(error.get("code"), str) and re.fullmatch(r"[A-Z][A-Z0-9_]+", error["code"])):
        found.append("error.code is not a reason code")
    if not (isinstance(error.get("message"), str) and error["message"].strip()):
        found.append("error.message is missing")
    if set(error) - ERROR_KEYS:
        found.append(f"unexpected error keys: {sorted(set(error) - ERROR_KEYS)}")
    found += [f"leak ({kind}) in the body" for pattern, kind in LEAKS if pattern.search(raw)]
    found += [f"the request text was echoed: {text}" for text in sent if text and text in raw]
    return found
