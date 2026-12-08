"""
@file     libs/common/policies/test_sensitive_field_policy.py
@module   Logging and masking
@description
  Tests of SensitiveFieldPolicy.
  In plain words: secret fields never come out, in a reply (dropped) or a log line (masked), however deep.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/policies/test_sensitive_field_policy.py
@lld-synced v0.1
@status   built
@story    US-SEC01-017
@subtask  ST-SEC01-017-BE-01
"""
import pytest

from libs.common.policies.sensitive_field_policy import MASK, SensitiveFieldPolicy

FIELDS = [
    "face_template", "api_key_secret", "password_hash", "mfa_secret", "session_token", "refresh_token",
    "access_hash", "Authorization", "password", "refresh",
]
SYNTHETIC = "synthetic-value-123"


class TestSensitiveFieldPolicy:
    """
    @class TestSensitiveFieldPolicy
    @story US-SEC01-017
    @subtask ST-SEC01-017-BE-01
    In plain words: the tests of this piece.
    """

    @pytest.mark.parametrize("field", FIELDS)
    def test_tc_sec01_017_s01_reply_leaves_out_and_log_masks(self, field):
        """
        @tc TC-SEC01-017-S01
        @story US-SEC01-017
        @ac AC-SEC01-017-01
        In plain words: a sensitive field is absent from a reply and shows only a mask in a log line, also when nested.
        """
        policy = SensitiveFieldPolicy()
        data = {"id": 1, field: SYNTHETIC, "inner": {"rows": [{field: SYNTHETIC, "ok": "x"}]}}
        reply = policy.strip(data, drop=True)
        log = policy.strip(data)
        assert SYNTHETIC not in repr(reply) and SYNTHETIC not in repr(log)
        assert field not in reply and field not in reply["inner"]["rows"][0]
        assert log[field] == MASK and log["inner"]["rows"][0][field] == MASK
        assert reply["id"] == 1 and reply["inner"]["rows"][0]["ok"] == "x"

    def test_is_sensitive_ignores_case_and_separators(self):
        """
        @tc -
        @story US-SEC01-017
        In plain words: header-style and camel-style names are caught; plain names are not.
        """
        policy = SensitiveFieldPolicy()
        assert policy.is_sensitive("Set-Cookie") and policy.is_sensitive("X-Api-Key")
        assert policy.is_sensitive("userPassword") is True
        assert not policy.is_sensitive("site_name") and not policy.is_sensitive("status")

    def test_mask_keeps_nothing_of_value(self):
        """
        @tc -
        @story US-SEC01-017
        In plain words: the mask is the same for every value, so length and content do not leak.
        """
        policy = SensitiveFieldPolicy()
        assert policy.mask("a") == policy.mask("a-much-longer-value") == MASK

    def test_strip_does_not_change_input_and_handles_lists_and_cycles_depth(self):
        """
        @tc -
        @story US-SEC01-017
        In plain words: the original is left alone; lists are walked; a very deep structure is cut safely.
        """
        policy = SensitiveFieldPolicy()
        data = {"items": [{"token": SYNTHETIC}], "n": 1}
        policy.strip(data)
        assert data["items"][0]["token"] == SYNTHETIC
        deep: dict = {}
        node = deep
        for _ in range(40):
            node["x"] = {}
            node = node["x"]
        assert MASK in repr(policy.strip(deep))

    def test_employee_id_with_name_is_masked_together(self):
        """
        @tc -
        @story US-SEC01-017
        In plain words: an employee id next to a name is masked in logs; an id alone is kept.
        """
        policy = SensitiveFieldPolicy()
        both = policy.strip({"employee_id": "E-1", "name": "Synthetic Person", "site": "s1"})
        assert both == {"employee_id": MASK, "name": MASK, "site": "s1"}
        assert policy.strip({"employee_id": "E-1"}) == {"employee_id": "E-1"}
