"""
@file     scripts/test_export_reason_codes.py
@module   API documentation
@description  The reason code reference lists every photo refusal code of the API, with the status and the action, and every platform code.
@author   Deepmindz
@version  0.1.0
@lld      EPIC-API-05
@lld-synced v0.1
@status   built
@story    US-API05-001
@subtask  ST-API05-001-BE-09
"""
from libs.common import RejectionReplyPolicy
from libs.common.enums.rejection_code_enum import RejectionCode
from scripts.export_reason_codes import ACTION, PLATFORM, main, render


class TestExportReasonCodes:
    def test_every_photo_code_has_an_action_and_a_known_reply(self):
        """@tc TC-API05-001-P30"""
        policy = RejectionReplyPolicy()
        for member in RejectionCode:
            assert member.value in ACTION and policy.known(member.value)

    def test_every_code_and_status_is_in_the_text(self):
        """@tc TC-API05-001-P31"""
        text = render()
        for member in RejectionCode:
            assert f"`{member.value}`" in text
        for cls, _, _ in PLATFORM:
            assert f"| `{cls.code}` | {cls.http_status} |" in text

    def test_a_spoof_code_is_422_and_an_unreadable_image_is_400(self):
        """@tc TC-API05-001-P32"""
        text = render()
        assert "| `SPOOF_DETECTED_PASSIVE_PAD` | 422 |" in text and "| `INVALID_IMAGE` | 400 |" in text

    def test_the_file_is_written(self, tmp_path):
        """@tc TC-API05-001-P33"""
        assert main(["x", str(tmp_path)]) == 0
        assert (tmp_path / "REASON-CODES.md").read_text(encoding="utf-8").startswith("# FaceDetectAPI reason codes")


class TestIntegrationGuide:
    def test_the_guide_names_every_route_of_the_device_api_and_the_reference_is_current(self):
        """@tc TC-API05-001-P34"""
        import json
        from pathlib import Path

        import pytest

        from scripts.export_openapi import describe

        folder = Path(__file__).resolve().parents[3] / "Docs" / "integration"
        guide = folder / "INTEGRATION-GUIDE.md"
        if not guide.exists():
            pytest.skip("the documents are not in this checkout")
        text = guide.read_text(encoding="utf-8")
        for path in json.loads(json.dumps(describe("recognition-api")))["paths"]:
            assert path in text, path
        assert (folder / "REASON-CODES.md").read_text(encoding="utf-8") == render()
