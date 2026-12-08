"""
@file     libs/pipeline/ports/test_stand_ins.py
@module   Platform security
@description
  Tests of the stand-ins: decoder, embedder, gate, live person, policy.
  In plain words: each stand-in behaves as the LLD says and marks itself as a stand-in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/ports/test_stand_ins.py
@lld-synced v0.1
@status   built
@story    US-API01-003
@subtask  ST-API01-003-BE-06
"""

import asyncio
import json
import logging

import pytest

from config.enrolment import EnrolmentSettings
from libs.ml_runtime import DecodedImage, InvalidImageException
from libs.ml_runtime.ports.ml_fakes import FakeFaceEmbedder, FakeImageDecoder
from libs.pipeline import CallRecordService, CaptureStageService, GateProfilePolicy, PolicyReaderPort
from libs.pipeline.ports.check_log_fakes import LoggingCheckLog, NullUsageCounter
from libs.pipeline.ports.live_person_fakes import FakeLivePerson
from libs.pipeline.ports.policy_fakes import DefaultPolicyReader
from libs.pipeline.ports.presence_gate_fakes import FakePresenceGate


class TestStandIns:
    """
    @class TestStandIns
    @story US-API01-003
    @subtask ST-API01-003-BE-06
    In plain words: the tests of the stand-ins.
    """

    def test_fake_decoder_and_embedder(self):
        """
        @tc TC-API01-002-J03
        @story US-API01-002
        """
        img = FakeImageDecoder().decode(b"abc")
        assert (img.width, img.height) == (640, 480)
        with pytest.raises(InvalidImageException):
            FakeImageDecoder().decode(b"")
        a, b, c = (FakeFaceEmbedder().embed(DecodedImage(1, 1, x)) for x in (b"abc", b"abc", b"xyz"))
        assert a == b and a.vector != c.vector and len(a.vector) == 512 and a.model_version == "stand-in-0"
        assert abs(sum(v * v for v in a.vector) - 1.0) < 1e-9

    def test_fake_gate_passes_and_marks_itself(self):
        """
        @tc TC-API01-002-P03
        @story US-API01-002
        """
        gate = FakePresenceGate()
        verdict = gate.assess([DecodedImage(1, 1, b"")], GateProfilePolicy().enrol_profile())
        assert verdict.passed and verdict.best() == 0 and verdict.figures["stand_in"] is True and verdict.figures["faces_found"] == 1
        assert gate.assess([], GateProfilePolicy().enrol_profile()).code == "NO_FACE"

    def test_fake_live_person_accepts_only_the_test_challenge(self):
        """
        @tc TC-API01-003-J02
        @story US-API01-003
        """
        live = FakeLivePerson()
        assert live.consume_challenge("t1", "test-ok") and live.consume_challenge("t1", "test-ok") and not live.consume_challenge("t1", "other-challenge")
        out = live.check([DecodedImage(1, 1, b"")], "burst")
        assert (out.is_live, out.tier, out.signals) == (True, "burst", {"stand_in": 1.0})

    def test_the_stand_ins_work_inside_the_capture_stage(self):
        """
        @tc TC-API01-003-P02
        @story US-API01-003
        """
        import base64
        stage = CaptureStageService(FakeImageDecoder(), FakePresenceGate(), FakeLivePerson())
        out = stage.run("t1", [base64.b64encode(b"abc").decode()] * 2, None, "test-ok", True)
        assert out.live.is_live and out.figures["stand_in"] is True

    def test_default_policy_reader(self):
        """
        @tc TC-API01-003-J04
        @story US-API01-003
        """
        reader: PolicyReaderPort = DefaultPolicyReader()
        p = reader.read("any-tenant")
        assert (p.threshold, p.min_threshold, p.presence_check_on, p.liveness_check_on, p.min_photos) == (0.42, 0.3, True, True, 1)
        assert (p.standalone_liveness_on, p.infrared_on, p.weaker_tier_allowed, p.candidates_to_device) == (True, False, True, False)
        assert reader.read("a") == reader.read("b")

    def test_enrolment_settings_equal_the_enrolment_profile_in_use(self):
        """
        @tc TC-API01-002-J04
        @story US-API01-002
        """
        s, g = EnrolmentSettings(), GateProfilePolicy().enrol_profile()
        assert (s.min_face_height_pct, s.min_face_height_px, s.min_sharpness, s.min_brightness, s.max_brightness) == (
            g.min_face_height_pct, g.min_face_height_px, g.min_sharpness, g.min_brightness, g.max_brightness)
        assert (s.max_second_face_pct, s.max_center_offset_pct, s.max_yaw, s.max_pitch, s.max_roll) == (
            g.max_second_face_pct, g.max_center_offset_pct, g.max_yaw, g.max_pitch, g.max_roll)
        assert (s.metadata_max_keys, s.metadata_max_chars, s.metadata_max_bytes, s.same_id_scope) == (20, 200, 4000, "group")

    def test_logging_call_log_writes_one_json_line_with_no_picture_or_name(self, caplog):
        """
        @tc TC-API01-010-S01
        @story US-API01-010
        @owasp A09 AC-SEC-API-01-10
        """
        log = LoggingCheckLog()
        service = CallRecordService(log, NullUsageCounter())
        with caplog.at_level(logging.INFO, logger="fdapi.calls"):
            asyncio.run(service.record("tenant-a", "fdk_abc", "site-1", "enrolled", "req-1", {"total": 12.0}, image=b"PIXELS", full_name="Asha Rao", vector=[0.1]))
        assert log.count() == 1 and len(caplog.records) == 1
        line = json.loads(caplog.records[0].getMessage())
        assert line["stand_in"] is True and line["outcome"] == "enrolled" and line["tenant_id"] == "tenant-a"
        assert "PIXELS" not in caplog.text and "Asha" not in caplog.text and "vector" not in line

    def test_the_null_usage_counter_does_nothing(self):
        """
        @tc -
        @story US-API01-010
        """
        assert asyncio.run(NullUsageCounter().count("tenant-a", False)) is None
