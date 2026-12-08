"""
@file     tests/security/test_first_admin_link.py
@module   Tenant administration
@description
  Security test: the first-admin invitation.
  In plain words: the value of the link is returned once to the mail step only; the account and the link rows hold no readable form of it.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-003
@subtask  ST-PLT01-002-BE-07
"""
import asyncio
import uuid

from apps.admin_api.utils.test_first_admin_adapter_util import adapter


class TestFirstAdminLink:
    """
    @class TestFirstAdminLink
    @story US-PLT01-003
    @subtask ST-PLT01-002-BE-07
    @owasp A02 AC-SEC-PLT-05-06
    In plain words: nothing stored or returned to the caller of the account steps shows a usable link, other than the one-time value.
    """

    def test_no_stored_row_holds_the_link_or_a_readable_password(self):
        """@tc TC-PLT01-003-S01"""
        a, users, links = adapter()
        tenant = uuid.uuid4()
        uid = asyncio.run(a.create_first_admin(tenant, "Asha Rao", "asha@example.com"))
        raw = asyncio.run(a.issue_invitation(uid))
        stored = " ".join(str(v.__dict__) for v in [*users.rows.values(), *links.rows.values()])
        assert raw not in stored
        assert users.rows[uid].status == "invited" and users.rows[uid].password_hash.startswith("$argon2")

    def test_state_reading_never_returns_the_link(self):
        """@tc TC-PLT01-003-S01"""
        a, _, _ = adapter()
        tenant = uuid.uuid4()
        uid = asyncio.run(a.create_first_admin(tenant, "A", "a@example.com"))
        asyncio.run(a.issue_invitation(uid))
        assert asyncio.run(a.invitation_state(tenant, uid)) in ("pending", "accepted")
