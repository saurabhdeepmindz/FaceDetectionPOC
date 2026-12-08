"""
@file     tests/security/conftest.py
@module   Security test set
@description
  The security test kit: make a synthetic tenant, a key for it, a client signed in as a role, a fake clock
  fixture; marks every test under tests/security with the pytest marker `security`.
  In plain words: the shared helpers every security test uses so each story can write its attack test first.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/conftest.py
@lld-synced v0.1
@status   built
@story    US-SEC01-028
@subtask  ST-SEC01-028-IN-01
"""
import itertools
import os
import secrets
import uuid
from collections.abc import Callable
from pathlib import Path

import pytest

from tests.security.helpers.fake_clock import FakeClock

SECURITY_DIR = Path(__file__).resolve().parent

# The real apps are built from the environment; the security tests run them as a test deployment (plain HTTP
# test client). The production profile is tested on its own in config/ and in the transport tests.
os.environ.setdefault("ENVIRONMENT", "test")


class SecurityTestKit:
    """
    @class SecurityTestKit
    @story US-SEC01-028
    @subtask ST-SEC01-028-IN-01
    In plain words: makes synthetic tenants, keys and signed-in clients for the security tests.
    @dependencies none
    Class RTM: US-SEC01-028 | ST-SEC01-028-IN-01 | no contract
    """

    def __init__(self, clock: FakeClock) -> None:
        self.clock = clock
        self._counter = itertools.count(1)
        self._keys: dict[str, str] = {}
        self._app_factory: Callable[[], object] | None = None
        self._session_issuer: Callable[[object, str], dict[str, str]] | None = None

    def make_tenant(self, name: str | None = None) -> dict[str, str]:
        """
        @method SecurityTestKit.make_tenant
        @story US-SEC01-028
        Returns a synthetic tenant (new id, name). Held in memory only; no database.
        """
        n = next(self._counter)
        return {"tenant_id": str(uuid.uuid4()), "name": name or f"tenant-{n}"}

    def key_for(self, tenant: dict[str, str]) -> str:
        """
        @method SecurityTestKit.key_for
        @story US-SEC01-028
        Returns a synthetic raw API key for the tenant (random, test only, not a real secret); the same
        tenant gets the same key within one test.
        """
        return self._keys.setdefault(tenant["tenant_id"], "test-key-" + secrets.token_urlsafe(24))

    def use_app(self, app_factory: Callable[[], object], session_issuer: Callable[[object, str], dict[str, str]]) -> None:
        """
        Plugs in how a test gets an application and a signed-in session for a role (headers or cookies the
        real sign-in produces). The kit never fakes the check itself, so a test goes through the real guard.
        """
        self._app_factory = app_factory
        self._session_issuer = session_issuer

    def client_as(self, role):
        """
        @method SecurityTestKit.client_as
        @story US-SEC01-028
        Returns a test client for the application, signed in as `role` through the plugged-in issuer.
        Raises LookupError until `use_app` is called, so a test cannot pass without a real application.
        """
        if self._app_factory is None or self._session_issuer is None:
            raise LookupError("no application plugged in: call kit.use_app(app_factory, session_issuer) first")
        from starlette.testclient import TestClient

        app = self._app_factory()
        client = TestClient(app)
        client.headers.update(self._session_issuer(app, str(getattr(role, "name", role))))
        return client


@pytest.fixture
def fake_clock() -> FakeClock:
    return FakeClock()


@pytest.fixture
def kit(fake_clock: FakeClock) -> SecurityTestKit:
    return SecurityTestKit(fake_clock)


def pytest_collection_modifyitems(items) -> None:
    """Every test under tests/security carries the marker `security` (run with `pytest -m security`)."""
    for item in items:
        if SECURITY_DIR in Path(str(item.fspath)).resolve().parents:
            item.add_marker(pytest.mark.security)
