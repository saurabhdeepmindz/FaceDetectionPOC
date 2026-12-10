"""
@file     tests/security/test_stored_data_shape.py
@module   Privacy
@description
  Proves from the table definitions what is kept about a person: a face is a vector with its model version, never an image; a key is a hash; a password is a hash.
  In plain words: no table has a column for a photo, except the sealed photo of an unfinished bulk upload; any new image-like column fails this test until it is looked at.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API07-005, US-API07-007, US-API07-010
@subtask  ST-API07-007-BE-06
@owasp    A02 AC-SEC-API-07-07
"""
import pytest
from sqlalchemy import LargeBinary

from libs.common import DbBase
from scripts.export_openapi import build_app

pytestmark = pytest.mark.security

IMAGE_WORDS = ("image", "photo", "picture", "jpeg", "png", "blob", "frame")
# table -> column that may look like an image, with the reason
ALLOWED = {("upload_job_photos", "sealed"): "the photo of an unfinished bulk upload, sealed with the secret cipher and deleted when its row is processed"}


@pytest.fixture(scope="module")
def tables():
    build_app("admin-api")
    build_app("recognition-api")
    return {t.name: {c.name: c for c in t.columns} for t in DbBase.metadata.tables.values()}


class TestStoredDataShape:
    def test_no_column_holds_an_image(self, tables):
        """@tc TC-API07-005-S10"""
        bad = []
        for table, columns in tables.items():
            for name, column in columns.items():
                looks = isinstance(column.type, LargeBinary) or any(w in name.lower() for w in IMAGE_WORDS)
                if looks and (table, name) not in ALLOWED:
                    bad.append((table, name))
        assert not bad, f"columns that may hold an image: {bad}"

    def test_a_face_is_a_vector_with_its_model_version_and_the_tenant(self, tables):
        """@tc TC-API07-007-S10"""
        columns = tables["face_templates"]
        assert {"embedding", "model_version", "tenant_id", "employee_id", "version", "is_current"} <= set(columns)
        assert type(columns["embedding"].type).__name__.upper().startswith("VECTOR") or "vector" in str(columns["embedding"].type).lower()
        assert columns["model_version"].nullable is False

    def test_keys_and_passwords_are_kept_as_hashes_only(self, tables):
        """@tc TC-API07-010-S10"""
        assert "key_hash" in tables["api_keys"] and not {"key", "secret", "api_key", "key_secret"} & set(tables["api_keys"])
        assert "password_hash" in tables["admin_users"] and "password" not in tables["admin_users"]
        assert "token_hash" in tables["invitation_links"] and "token" not in tables["invitation_links"]

    def test_the_second_factor_secret_is_kept_encrypted(self, tables):
        """@tc TC-API07-010-S11"""
        assert "secret_encrypted" in tables["mfa_factors"] and "secret" not in tables["mfa_factors"]

    def test_a_deletion_record_holds_no_name_and_no_face_data(self, tables):
        """@tc TC-API07-003-S10"""
        assert set(tables["deletion_records"]) == {"id", "tenant_id", "group_id", "external_user_id", "requested_by", "channel", "completed_at"}
