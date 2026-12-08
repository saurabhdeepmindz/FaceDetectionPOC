"""
@file     tests/security/test_token_randomness.py
@module   Session and credentials
@description
  Security test of AC-SEC-PLT-11 (TC-SEC01-013-S02): tokens, session values, links and one-time values come from the secure random source and are long enough; a plain random call in security code is refused by the static rule.
  In plain words: every secret value is made by the platform's secure random source, is long and never repeats; the code gate refuses the ordinary random module.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_token_randomness.py
@lld-synced v0.1
@status   built
@story    US-SEC01-013
@subtask  ST-SEC01-013-BE-07
"""
import re
import secrets
from pathlib import Path

import pytest

from libs.common import SecureTokenService
from scripts.gate_static_rules import StaticRulesGate

BACKEND = Path(__file__).resolve().parents[2]
SECURITY_LIBS = ("accounts", "api_keys", "access", "audit", "common", "cache", "security")
URL_SAFE = re.compile(r"[A-Za-z0-9_-]+")


class TestTokenRandomness:
    """
    @class TestTokenRandomness
    @story US-SEC01-013
    @subtask ST-SEC01-013-BE-07
    @owasp A02 AC-SEC-PLT-11
    In plain words: the security tests of the story: the source and length of every secret value (TC-SEC01-013-S02).
    """

    def test_token_length_and_source(self, monkeypatch):
        """
        @tc TC-SEC01-013-S02
        @story US-SEC01-013
        @ac AC-SEC01-013-02
        In plain words: a token is made by `secrets`, has at least 256 bits, uses URL-safe characters and never repeats.
        """
        calls = []
        real = secrets.token_urlsafe
        monkeypatch.setattr(secrets, "token_urlsafe", lambda n: calls.append(n) or real(n))
        service = SecureTokenService()
        tokens = [service.new_token() for _ in range(2000)]
        assert calls == [32] * 2000
        assert len(set(tokens)) == 2000
        assert all(len(t) >= 43 and URL_SAFE.fullmatch(t) for t in tokens)
        for short in (0, 8, 15, True, 2.5, "32", None):
            with pytest.raises(ValueError):
                service.new_token(short)

    def test_one_time_digits_come_from_the_secure_source(self, monkeypatch):
        """
        @tc TC-SEC01-013-S02
        @story US-SEC01-013
        @ac AC-SEC01-013-02
        In plain words: a one-time number uses `secrets.choice`, keeps leading zeros and has the length asked for (6 or more).
        """
        picks = []
        real = secrets.choice
        monkeypatch.setattr(secrets, "choice", lambda seq: picks.append(1) or real(seq))
        service = SecureTokenService()
        digits = service.new_digits(8)
        assert len(digits) == 8 and digits.isdigit() and len(picks) == 8
        assert any(service.new_digits(6).startswith("0") for _ in range(300))
        for bad in (0, 5, 65, True, "6", None):
            with pytest.raises(ValueError):
                service.new_digits(bad)

    def test_the_ordinary_random_module_is_not_used_to_make_a_value(self, monkeypatch):
        """
        @tc TC-SEC01-013-S02
        @story US-SEC01-013
        @ac AC-SEC01-013-02
        In plain words: even if the ordinary random module is broken, tokens are still made (they never depended on it).
        """
        import random

        def broken(*args, **kwargs):
            raise AssertionError("the ordinary random module was used")

        for name in ("random", "randint", "choice", "choices", "getrandbits", "randrange", "sample", "shuffle"):
            monkeypatch.setattr(random, name, broken)
        service = SecureTokenService()
        assert service.new_token() and service.new_digits(6)

    @pytest.mark.parametrize("source", [
        "import random\nvalue = random.random()\n",
        "from random import choice\nvalue = choice('abc')\n",
        "import random as r\nvalue = r.getrandbits(64)\n",
    ])
    def test_the_static_rule_refuses_the_ordinary_random_module_in_security_code(self, tmp_path, source):
        """
        @tc TC-SEC01-013-S02
        @story US-SEC01-013
        @ac AC-SEC01-013-02
        In plain words: the same code is refused in a security folder, and the finding names the rule.
        """
        folder = tmp_path / "accounts"
        folder.mkdir()
        file = folder / "made_token.py"
        file.write_text(source, encoding="utf-8")
        findings = StaticRulesGate().scan_file(file)
        assert findings and all("no-random-in-security" in f for f in findings)

    def test_no_security_code_of_the_project_uses_the_ordinary_random_module(self):
        """
        @tc TC-SEC01-013-S02
        @story US-SEC01-013
        @ac AC-SEC01-013-02
        In plain words: a scan of the real libraries finds no refusal of the random rule.
        """
        findings = []
        for name in SECURITY_LIBS:
            folder = BACKEND / "libs" / name
            if folder.is_dir():
                findings += [f for f in StaticRulesGate().run(folder) if "no-random-in-security" in f]
        assert findings == []

    def test_a_value_made_by_each_issuer_is_unique_and_long(self):
        """
        @tc TC-SEC01-013-S02
        @story US-SEC01-013
        @ac AC-SEC01-013-02
        In plain words: two session creations never give the same access or refresh value, and each is at least 43 characters.
        """
        import asyncio
        import uuid

        from libs.accounts.policies.session_time_policy import SessionTimePolicy
        from libs.accounts.services.session_service import SessionService
        from libs.common import FakeClock
        from tests.security.helpers.memory_session_repository import MemorySessionRepository

        service = SessionService(MemorySessionRepository(), SecureTokenService(), SessionTimePolicy(), FakeClock())
        user = uuid.uuid4()
        made = [asyncio.run(service.create(user)) for _ in range(50)]
        values = [m["access"] for m in made] + [m["refresh"] for m in made]
        assert len(set(values)) == 100 and all(len(v) >= 43 for v in values)
