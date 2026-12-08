"""
@file     libs/presence_gate/policies/test_gate_hint_and_rules.py
@module   Device API: presence gate
@description
  Tests of the hints and of the rule policy on its own.
  In plain words: a hint for every gate code, none with a number; the rules return codes.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/policies/test_gate_hint_and_rules.py
@lld-synced v0.1
@status   built
@story    US-API04-002
@subtask  ST-API04-002-BE-04
@contract C-API04-02
"""

from libs.presence_gate import GateFigures, GateHintPolicy, GateLimits, GateRulesPolicy

CODES = ["NO_FACE", "ROAMING_TOO_FAR", "FACE_OFF_CENTER", "HEAD_TURNED_AWAY", "HEAD_TILTED_AWAY", "HEAD_TILTED_ROLL", "MULTIPLE_FOREGROUND_FACES"]


class TestGateHint:
    """
    @class TestGateHint
    @story US-API04-002
    @subtask ST-API04-002-BE-04
    In plain words: the tests of the hints and the rules.
    """

    def test_every_gate_code_has_a_plain_hint_without_numbers(self):
        """
        @tc TC-API04-002-J02
        @story US-API04-002
        """
        policy = GateHintPolicy()
        hints = [policy.hint_for(c) for c in CODES]
        assert all(h and not any(ch.isdigit() for ch in h) for h in hints) and policy.hint_for("ROAMING_TOO_FAR") == "Step closer."
        assert policy.hint_for(None) == "Hold still."

    def test_rules_return_codes_and_the_limit_itself_passes(self):
        """
        @tc TC-API04-001-J08
        @story US-API04-001
        """
        rules, limits = GateRulesPolicy(), GateLimits()
        assert rules.check_height(GateFigures(face_height_pct=17.9), 100, limits) == "ROAMING_TOO_FAR"
        assert rules.check_height(GateFigures(face_height_pct=18.0), 80, limits) is None
        assert rules.check_height(GateFigures(face_height_pct=30.0), 79, limits) == "ROAMING_TOO_FAR"
        assert rules.check_centre(GateFigures(face_center_offset_pct=32.0), limits) is None
        assert rules.check_centre(GateFigures(face_center_offset_pct=32.1), limits) == "FACE_OFF_CENTER"
        assert rules.check_pose(GateFigures(yaw=-22.1), limits) == "HEAD_TURNED_AWAY"
        assert rules.check_pose(GateFigures(yaw=1, pitch=22.1, roll=99), limits) == "HEAD_TILTED_AWAY"
        assert rules.check_dominance(180.0, 100.0, limits) is None and rules.check_dominance(179.0, 100.0, limits) == "MULTIPLE_FOREGROUND_FACES"


class TestGateLimitsPort:
    """
    @class TestGateLimitsPort
    @story US-API04-003
    @subtask ST-API04-003-BE-01
    In plain words: the shape test of the limits port.
    """

    def test_a_stub_satisfies_the_port_and_a_foreign_group_gives_nothing(self):
        """
        @tc TC-API04-003-C03
        @story US-API04-003
        @owasp A01 AC-SEC-API-04-02
        """
        from libs.presence_gate import GateLimitsPort

        class Stub:
            def read(self, tenant_id, group_id):
                return {"min_height_pct": 20.0} if (tenant_id, group_id) == ("t1", "g1") else {}

        port: GateLimitsPort = Stub()
        assert port.read("t1", "g1") == {"min_height_pct": 20.0} and port.read("t2", "g1") == {} and port.read("t1", None) == {}
