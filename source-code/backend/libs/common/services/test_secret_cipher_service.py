"""
@file     libs/common/services/test_secret_cipher_service.py
@module   Session and credentials
@description
  Unit tests of the secret cipher service.
  In plain words: the ciphertext hides the secret, every call uses a new nonce, and any change makes decrypt refuse.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/test_secret_cipher_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-016
@subtask  ST-SEC01-016-BE-01
@owasp   A02 AC-SEC-PLT-08
"""
import base64
import os

import pytest
from pydantic import SecretStr

from config.security_settings import SecuritySettings
from libs.common.services.secret_cipher_service import SecretCipherService

KEY = base64.urlsafe_b64encode(bytes(range(32))).decode()
OTHER = base64.urlsafe_b64encode(bytes(range(1, 33))).decode()


def _svc(key=KEY):
    return SecretCipherService(SecuritySettings(environment="test", secret_cipher_key=SecretStr(key) if key is not None else None))


class TestSecretCipherService:
    """
    @class TestSecretCipherService
    @story US-SEC01-016
    @subtask ST-SEC01-016-BE-01
    @owasp A02 AC-SEC-PLT-08
    In plain words: the unit tests of this piece (supporting, no TC id).
    """

    def test_round_trip_and_the_plain_text_is_not_in_the_blob(self):
        """
        @tc -
        @story US-SEC01-016
        """
        blob = _svc().encrypt("JBSWY3DPEHPK3PXP")
        assert blob.startswith("v1.") and "JBSWY3DPEHPK3PXP" not in blob
        assert _svc().decrypt(blob) == "JBSWY3DPEHPK3PXP"

    def test_unicode_and_empty_text_round_trip(self):
        """
        @tc -
        @story US-SEC01-016
        """
        svc = _svc()
        for text in ("", "pässwörd-日本語-🔐", "x" * 5000):
            assert svc.decrypt(svc.encrypt(text)) == text

    def test_every_call_uses_a_new_nonce(self):
        """
        @tc -
        @story US-SEC01-016
        """
        svc = _svc()
        assert len({svc.encrypt("same") for _ in range(20)}) == 20

    def test_a_changed_blob_is_refused(self):
        """
        @tc -
        @story US-SEC01-016
        In plain words: flipping any one byte (nonce, text or tag) makes decrypt refuse.
        """
        svc = _svc()
        blob = svc.encrypt("secret-seed")
        raw = bytearray(base64.urlsafe_b64decode(blob[3:]))
        for i in range(len(raw)):
            changed = bytearray(raw)
            changed[i] ^= 1
            with pytest.raises(ValueError, match="cannot decrypt"):
                svc.decrypt("v1." + base64.urlsafe_b64encode(bytes(changed)).decode())

    def test_another_key_cannot_read_it(self):
        """
        @tc -
        @story US-SEC01-016
        """
        with pytest.raises(ValueError, match="cannot decrypt"):
            _svc(OTHER).decrypt(_svc().encrypt("secret-seed"))

    def test_a_blob_cannot_be_moved_to_another_context(self):
        """
        @tc -
        @story US-SEC01-016
        In plain words: a seed encrypted for user A is refused when it is read for user B.
        """
        svc = _svc()
        blob = svc.encrypt("seed", context="user-A")
        assert svc.decrypt(blob, context="user-A") == "seed"
        for context in ("user-B", ""):
            with pytest.raises(ValueError, match="cannot decrypt"):
                svc.decrypt(blob, context=context)

    @pytest.mark.parametrize("blob", ["", "v1.", "v2.AAAA", "nodot", "v1.!!!!", "v1.AAAA", None, 5, b"v1.AAAA"])
    def test_a_bad_blob_gives_one_refusal(self, blob):
        """
        @tc -
        @story US-SEC01-016
        """
        with pytest.raises(ValueError, match="cannot decrypt"):
            _svc().decrypt(blob)  # type: ignore[arg-type]

    @pytest.mark.parametrize("key", [None, "", "not base64 !!", base64.urlsafe_b64encode(os.urandom(16)).decode(), base64.urlsafe_b64encode(os.urandom(33)).decode()])
    def test_a_missing_or_wrong_size_key_stops_start_up(self, key):
        """
        @tc -
        @story US-SEC01-016
        """
        with pytest.raises(ValueError):
            _svc(key)

    def test_the_key_text_is_not_in_the_error(self):
        """
        @tc -
        @story US-SEC01-016
        """
        with pytest.raises(ValueError) as caught:
            _svc("short-key-text-1234")
        assert "short-key-text-1234" not in str(caught.value)

    def test_plain_text_must_be_text(self):
        """
        @tc -
        @story US-SEC01-016
        """
        with pytest.raises(ValueError):
            _svc().encrypt(b"bytes")  # type: ignore[arg-type]
