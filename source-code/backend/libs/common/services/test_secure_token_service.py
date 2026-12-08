"""
@file     libs/common/services/test_secure_token_service.py
@module   Credential storage
@description
  Tests of SecureTokenService.
  In plain words: tokens are long, different every time, drawn from `secrets`, and too-short requests are refused.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/test_secure_token_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-013
@subtask  ST-SEC01-013-BE-01
"""
import secrets

import pytest

from libs.common.services.secure_token_service import SecureTokenService
from scripts.gate_static_rules import StaticRulesGate


class TestSecureTokenService:
    """
    @class TestSecureTokenService
    @story US-SEC01-013
    @subtask ST-SEC01-013-BE-01
    In plain words: the tests of this piece.
    """

    def test_tc_sec01_013_s02(self, monkeypatch):
        """
        @tc TC-SEC01-013-S02
        @story US-SEC01-013
        @ac AC-SEC01-013-02
        In plain words: a token comes from the secure source, is long enough, never repeats, and a short one is refused.
        """
        calls = []
        real = secrets.token_urlsafe
        monkeypatch.setattr(secrets, "token_urlsafe", lambda n: calls.append(n) or real(n))
        service = SecureTokenService()
        tokens = {service.new_token() for _ in range(500)}
        assert len(tokens) == 500
        assert calls == [32] * 500
        assert all(len(t) >= 43 for t in tokens)
        with pytest.raises(ValueError):
            service.new_token(8)
        with pytest.raises(ValueError):
            service.new_digits(3)
        findings = StaticRulesGate().scan_file(SecureTokenService.__module__.replace(".", "/") + ".py")
        assert findings == []

    def test_token_is_url_safe_and_size_follows_nbytes(self):
        """
        @tc -
        @story US-SEC01-013
        In plain words: the token has only URL-safe characters and grows with the byte count.
        """
        service = SecureTokenService()
        assert len(service.new_token(64)) > len(service.new_token(16))
        assert set(service.new_token()) <= set(
            "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"
        )

    def test_digits_have_exact_length_and_vary(self):
        """
        @tc -
        @story US-SEC01-013
        In plain words: the digit string is the length asked, digits only, and differs between calls.
        """
        service = SecureTokenService()
        values = {service.new_digits(10) for _ in range(50)}
        assert all(len(v) == 10 and v.isdigit() for v in values)
        assert len(values) > 40

    @pytest.mark.parametrize("bad", [0, -1, 15, 257, "32", None, True])
    def test_bad_sizes_are_refused(self, bad):
        """
        @tc -
        @story US-SEC01-013
        In plain words: a size that is too small, too large or not a number is refused.
        """
        with pytest.raises(ValueError):
            SecureTokenService().new_token(bad)
