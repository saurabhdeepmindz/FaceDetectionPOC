"""
@file     tests/security/test_credential_storage.py
@module   Session and credentials
@description
  Security test of AC-SEC-PLT-07 (TC-SEC01-013-S01): a stored password, API key, session value and link are hashes, never the original.
  In plain words: whatever is saved to the database for a credential is a one-way hash; no column and no stored value can give the original back.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_credential_storage.py
@lld-synced v0.1
@status   built
@story    US-SEC01-013
@subtask  ST-SEC01-013-BE-07
"""
import asyncio
import hashlib
import re
import uuid

import pytest

from config.security_settings import SecuritySettings
from libs.accounts.models.admin_session_model import AdminSessionModel
from libs.accounts.models.admin_user_model import AdminUserModel
from libs.accounts.models.invitation_link_model import InvitationLinkModel
from libs.accounts.models.mfa_factor_model import MfaFactorModel
from libs.accounts.models.password_history_model import PasswordHistoryModel
from libs.accounts.policies.session_time_policy import SessionTimePolicy
from libs.accounts.services.password_hash_service import PasswordHashService
from libs.accounts.services.session_service import SessionService
from libs.api_keys.models.api_key_model import ApiKeyModel
from libs.api_keys.services.key_verification_service import KeyVerificationService
from libs.common import DbBase, FakeClock, SecureTokenService, UnauthorizedException
from tests.security.helpers.memory_session_repository import MemorySessionRepository

FAST = SecuritySettings(environment="test", password_hash_time_cost=1, password_hash_memory_kib=8, password_hash_parallelism=1)
ARGON2ID = re.compile(r"\$argon2id\$v=19\$m=\d+,t=\d+,p=\d+\$[A-Za-z0-9+/]+\$[A-Za-z0-9+/]+")
PLAIN_WORDS = ("password", "passwd", "secret", "token", "api_key", "apikey", "private_key", "seed", "otp", "one_time", "pin")
ALLOWED_COLUMNS = {
    "admin_users": {"password_hash"}, "password_history": {"password_hash"},
    "mfa_factors": {"secret_encrypted"}, "api_keys": {"key_id", "key_hash"},
    "admin_sessions": {"access_hash", "refresh_hash", "previous_refresh_hash"}, "invitation_links": {"token_hash"},
}
USER = uuid.UUID("33333333-3333-4333-8333-333333333333")


class _Lookup:
    def __init__(self, record):
        self.record = record

    async def find_by_key_id(self, key_id):
        return self.record if self.record and self.record["key_id"] == key_id else None


def _all_credential_columns():
    """Every column of every table that this epic owns and whose name hints at a credential."""
    found = {}
    for table in DbBase.metadata.tables.values():
        names = {c.name for c in table.columns if any(w in c.name for w in PLAIN_WORDS) and not c.name.endswith("_at")}
        if names:
            found[table.name] = names
    return found


class TestCredentialStorage:
    """
    @class TestCredentialStorage
    @story US-SEC01-013
    @subtask ST-SEC01-013-BE-07
    @owasp A02 AC-SEC-PLT-07
    In plain words: the security tests of the story: credentials are stored as hashes (TC-SEC01-013-S01).
    """

    def test_stored_password_and_key_are_hashes(self):
        """
        @tc TC-SEC01-013-S01
        @story US-SEC01-013
        @ac AC-SEC01-013-01
        In plain words: a saved password is an Argon2id hash with its own salt; a saved key is a SHA-256 hash.
        """
        service = PasswordHashService(FAST)
        original = "an-Original-Phrase-for-this-test"
        first, second = service.hash(original), service.hash(original)
        assert ARGON2ID.fullmatch(first) and first != second  # a salt of its own each time
        assert original not in first and original.lower() not in first.lower()
        assert service.verify(original, first) and not service.verify(original + "x", first)
        row = AdminUserModel(username="a@example.test", password_hash=first, role_code="PLATFORM_SUPER_ADMIN")
        assert row.password_hash == first and original not in row.password_hash
        history = PasswordHistoryModel(user_id=USER, password_hash=first)
        assert original not in history.password_hash

        raw_key = "key_" + SecureTokenService().new_token()[:20] + "." + SecureTokenService().new_token()
        stored = ApiKeyModel(tenant_id=USER, key_id=raw_key.split(".")[0], key_hash=hashlib.sha256(raw_key.encode()).hexdigest())
        assert re.fullmatch(r"[0-9a-f]{64}", stored.key_hash) and raw_key not in stored.key_hash
        assert raw_key.split(".")[1] not in (stored.key_id, stored.key_hash)

    def test_no_table_has_a_column_that_could_hold_an_original(self):
        """
        @tc TC-SEC01-013-S01
        @story US-SEC01-013
        @ac AC-SEC01-013-01
        In plain words: the only credential-like columns are hash columns (or the sealed second-factor seed); no plain one exists.
        """
        found = _all_credential_columns()
        for table, names in found.items():
            assert table in ALLOWED_COLUMNS, f"table {table} has credential-like columns {names}: add it to the test only if it is a hash"
            assert names <= ALLOWED_COLUMNS[table], f"{table}: {names - ALLOWED_COLUMNS[table]}"
        tables = DbBase.metadata.tables
        for table, names in ALLOWED_COLUMNS.items():
            assert table in tables, table
            for name in names:
                assert name in tables[table].columns, f"{table}.{name}"

    def test_column_sizes_fit_a_hash_and_not_a_long_text(self):
        """
        @tc TC-SEC01-013-S01
        @story US-SEC01-013
        @ac AC-SEC01-013-01
        In plain words: key and session hash columns are exactly SHA-256 size (64); the sealed seed column is a short text.
        """
        assert AdminSessionModel.__table__.c.access_hash.type.length == 64
        assert AdminSessionModel.__table__.c.refresh_hash.type.length == 64
        assert ApiKeyModel.__table__.c.key_hash.type.length == 64
        assert MfaFactorModel.__table__.c.secret_encrypted.type.length <= 512
        assert InvitationLinkModel.__table__.c.token_hash.type.length == 64

    def test_session_values_are_stored_as_hashes_only(self):
        """
        @tc TC-SEC01-013-S01
        @story US-SEC01-013
        @ac AC-SEC01-013-01
        In plain words: a new session keeps the SHA-256 of each value; the values themselves are only in the answer.
        """
        repo = MemorySessionRepository()
        service = SessionService(repo, SecureTokenService(), SessionTimePolicy(), FakeClock())
        made = asyncio.run(service.create(USER))
        row = repo.rows[made["session_id"]]
        assert row.access_hash == hashlib.sha256(made["access"].encode()).hexdigest()
        assert row.refresh_hash == hashlib.sha256(made["refresh"].encode()).hexdigest()
        for value in vars(row).values():
            assert value not in (made["access"], made["refresh"])

    def test_a_key_is_checked_by_its_hash_and_the_hash_alone_is_not_a_key(self):
        """
        @tc TC-SEC01-013-S01
        @story US-SEC01-013
        @ac AC-SEC01-013-01
        In plain words: the stored hash cannot be used as the key; the original key still works.
        """
        raw = "key_abc123.0123456789-original-part"
        record = {"key_id": "key_abc123", "key_hash": hashlib.sha256(raw.encode()).hexdigest(), "status": "active",
                  "tenant_id": USER, "scopes": ["read"]}
        verifier = KeyVerificationService(_Lookup(record))
        assert asyncio.run(verifier.verify(raw)).subject_id == "key_abc123"
        with pytest.raises(UnauthorizedException):
            asyncio.run(verifier.verify("key_abc123." + record["key_hash"]))
        with pytest.raises(UnauthorizedException):
            asyncio.run(verifier.verify(record["key_hash"]))
