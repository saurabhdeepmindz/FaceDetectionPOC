"""
@file     tests/security/test_reply_has_no_template.py
@module   Privacy
@description
  Walks the described replies of both APIs and fails when a reply names a face template, a vector, an image, a password or a key hash.
  In plain words: no route promises to send back a person's face data or a secret; the only listed exceptions are named with their reason.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API07-008
@subtask  ST-API07-008-BE-03
@owasp    A02 AC-SEC-API-07-08
"""
import json

import pytest

from libs.common import SensitiveFieldPolicy
from scripts.export_openapi import APPS, export_all

pytestmark = pytest.mark.security

# route and reply field that may be named although the policy calls it sensitive, with the reason
ALLOWED = {
    ("post", "/admin/v1/api-keys", "api_key"): "the secret of a new key is shown once at creation and never again",
}


def _names(node, found):
    if isinstance(node, dict):
        for key, value in node.items():
            if key in ("properties", "example", "examples", "value") and isinstance(value, dict):
                for name in value:
                    found.add(str(name))
            _names(value, found)
    elif isinstance(node, list):
        for item in node:
            _names(item, found)


@pytest.fixture(scope="module")
def described(tmp_path_factory):
    folder = tmp_path_factory.mktemp("openapi")
    export_all(folder)
    return {name: json.loads((folder / f"{name}.json").read_text(encoding="utf-8")) for name in APPS}


def _reply_names(spec):
    schemas = spec.get("components", {}).get("schemas", {})
    out = []
    for path, ops in spec["paths"].items():
        for method, op in ops.items():
            found = set()
            _names({k: v for k, v in op.get("responses", {}).items() if str(k).startswith("2")}, found)
            for ref in json.dumps(op.get("responses", {})).split('"$ref": "#/components/schemas/')[1:]:
                _names(schemas.get(ref.split('"')[0], {}), found)
            out.append((method, path, found))
    return out


class TestReplyHasNoTemplate:
    @pytest.mark.parametrize("name", sorted(APPS))
    def test_no_described_reply_names_face_data_or_a_secret(self, name, described):
        """@tc TC-API07-008-S01"""
        policy = SensitiveFieldPolicy()
        bad = [(m, p, f) for m, p, names in _reply_names(described[name]) for f in sorted(names) if policy.is_sensitive(f) and (m, p, f) not in ALLOWED]
        assert not bad, f"replies naming face data or secrets: {bad}"

    def test_the_policy_catches_the_names_it_is_meant_to(self):
        """@tc TC-API07-008-S02"""
        policy = SensitiveFieldPolicy()
        for field in ("face_template", "embedding", "vector", "image_base64", "password_hash", "key_hash", "totp_secret"):
            assert policy.is_sensitive(field), field
        assert not policy.is_sensitive("template_version")

    @pytest.mark.parametrize("name", sorted(APPS))
    def test_the_walk_really_reads_reply_fields(self, name, described):
        """@tc TC-API07-008-S03"""
        names = set().union(*(found for _, _, found in _reply_names(described[name])))
        assert len(names) >= (9 if name == "recognition-api" else 5), names  # the console replies are mostly not described field by field; the runtime tests cover them
        assert {"request_id", "outcome"} <= names or name == "admin-api"
