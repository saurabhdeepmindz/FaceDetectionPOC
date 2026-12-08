"""
@file     apps/admin_api/composition/test_auth_composition.py
@module   Admin API
@description
  Tests of the composition of the sign-in and credential routes.
  In plain words: the routers are built from settings and a factory, and a missing key stops the build.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-14
"""
import base64

import pytest
from pydantic import SecretStr

from apps.admin_api.composition import AuthComposition
from config.security_settings import SecuritySettings

KEY = base64.urlsafe_b64encode(bytes(range(32))).decode()


def _settings(**over):
    values = {"environment": "test", "secret_cipher_key": SecretStr(KEY), "audit_hmac_key": SecretStr("a-long-audit-key-" + "x" * 20)}
    values.update(over)
    return SecuritySettings(**values)


def _paths(composition):
    return {(m, r.path) for router in composition.routers() for r in router.routes for m in getattr(r, "methods", ())}


class TestAuthComposition:
    """
    @class TestAuthComposition
    @story US-LGN01-001
    @subtask ST-LGN01-001-BE-14
    In plain words: the unit tests of the composition root.
    """

    def test_every_sign_in_and_credential_route_is_there(self):
        """@tc -"""
        paths = _paths(AuthComposition(_settings(), lambda: None))
        for expected in [("POST", "/admin/v1/auth/login"), ("POST", "/admin/v1/auth/code"), ("POST", "/admin/v1/auth/link/check"),
                         ("POST", "/admin/v1/auth/password/set"), ("POST", "/admin/v1/auth/mfa/setup"), ("POST", "/admin/v1/auth/mfa/register"),
                         ("GET", "/admin/v1/auth/me")]:
            assert expected in paths

    @pytest.mark.parametrize("missing", ["secret_cipher_key", "audit_hmac_key"])
    def test_a_missing_key_stops_the_build(self, missing):
        """@tc -"""
        with pytest.raises(ValueError):
            AuthComposition(_settings(**{missing: None}), lambda: None)

    def test_building_opens_no_connection(self):
        """@tc -"""
        def factory():
            raise AssertionError("a session was opened while building")

        AuthComposition(_settings(), factory)
