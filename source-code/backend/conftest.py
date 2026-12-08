"""
@file    conftest.py
@module  test kit
@author  Deepmindz
@version 0.1.0
@status  built

Test files whose header says `@status pseudo` belong to a sprint that has not started. The pseudo-code of
later sprints is already copied into the tree, so pytest skips those files until /dev moves them to
`elaborated`. Without this, the baseline of every sprint would be red for work that is not due yet.
"""
import os
import re
from pathlib import Path

# Route tests build `create_app()` with settings from the environment; production (the default) now refuses stand-ins and missing services,
# so the test run names its own profile. Tests that need production pass their settings explicitly.
os.environ.setdefault("ENVIRONMENT", "test")
os.environ.setdefault("PIPELINE_STAND_INS", "true")

_PSEUDO = re.compile(r"@status\s+pseudo\b")


def pytest_ignore_collect(collection_path, config):
    p = Path(str(collection_path))
    if "postgres" in p.parts and not os.environ.get("FDAPI_PG_OWNER_URL"):
        return True  # needs a real PostgreSQL 16: set the FDAPI_PG_*_URL variables
    if p.suffix != ".py" or not (p.name.startswith("test_") or p.name.endswith("_test.py")):
        return None
    try:
        head = p.read_text(encoding="utf-8")[:1500]
    except OSError:
        return None
    return True if _PSEUDO.search(head) else None
