"""
@file     apps/admin_api/routers/auth/test_credential_links_router.py
@module   Session and credentials
@description
  Unit tests of the link check route.
  In plain words: body, answer, cookie, headers.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/routers/auth/test_credential_links_router.py
@lld-synced v0.1
@status   built
@story    US-LGN01-007
@subtask  ST-LGN01-007-BE-01
@contract C-LGN01-06
"""
from apps.admin_api.routers.auth.credential_links_router import FLOW_COOKIE
from tests.api.link_app_kit import LinkKit


class TestCredentialLinksRouter:
    def test_the_answer_has_purpose_and_step_and_the_value_only_in_a_cookie(self):
        """@tc TC-LGN01-007-J01"""
        kit = LinkKit()
        r = kit.check(kit.issue("reset"))
        assert r.status_code == 200 and r.json() == {"purpose": "reset", "next_step": "set_password"}
        cookie = r.headers["set-cookie"]
        assert cookie.startswith(FLOW_COOKIE + "=") and all(f in cookie for f in ("HttpOnly", "Secure", "SameSite=strict", "Max-Age=900", "Path=/admin/v1/auth"))
        value = cookie.split("=", 1)[1].split(";", 1)[0]
        assert value not in r.text and kit.flow.read(value) is not None
        assert r.headers["cache-control"] == "no-store"

    def test_a_refused_link_sets_no_cookie(self):
        """@tc TC-LGN01-007-P01"""
        r = LinkKit().check("A" * 43)
        assert r.status_code == 410 and "set-cookie" not in r.headers
