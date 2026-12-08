"""
@file     scripts/test_export_openapi.py
@module   API documentation
@description
  Unit test of the OpenAPI export script: writes one file per API into a folder, valid OpenAPI 3, with the
  standard failure body on every operation and no secret or address of the real system.
  In plain words: the export writes the two API description files and they contain what a reader needs and nothing secret.
@author   Deepmindz
@version  0.1.0
@lld      EPIC-SEC-01
@lld-synced v0.1
@status   built
@story    US-SEC01-026
@subtask  SW-1
"""
import json

from scripts.export_openapi import APPS, export_all


class TestExportOpenapi:
    def test_writes_one_file_per_api(self, tmp_path):
        written = export_all(tmp_path)
        assert sorted(p.name for p in written) == sorted(f"{name}.json" for name in APPS)

    def test_files_are_openapi_3_with_a_title(self, tmp_path):
        for path in export_all(tmp_path):
            spec = json.loads(path.read_text(encoding="utf-8"))
            assert spec["openapi"].startswith("3.")
            assert spec["info"]["title"].startswith("FaceDetectAPI")

    def test_every_operation_has_the_standard_failure_body(self, tmp_path):
        for path in export_all(tmp_path):
            spec = json.loads(path.read_text(encoding="utf-8"))
            assert "ErrorBody" in spec["components"]["schemas"]
            for methods in spec["paths"].values():
                for operation in methods.values():
                    ref = operation["responses"]["default"]["content"]["application/json"]["schema"]["$ref"]
                    assert ref.endswith("/ErrorBody")

    def test_no_server_address_is_written(self, tmp_path):
        for path in export_all(tmp_path):
            text = path.read_text(encoding="utf-8").lower()
            assert not any(word in text for word in ("postgres://", "redis://", "localhost", "127.0.0.1"))
