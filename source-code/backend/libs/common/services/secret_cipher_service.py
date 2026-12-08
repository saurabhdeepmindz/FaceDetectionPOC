"""
@file     libs/common/services/secret_cipher_service.py
@module   Session and credentials
@description
  Encrypts and decrypts small secrets (for example the second-factor seed of a user) with AES-256-GCM; the key comes from the settings.
  In plain words: a secret is stored only as ciphertext; a changed or foreign blob is refused, never half-read.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/secret_cipher_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-016
@subtask  ST-SEC01-016-BE-01
@owasp   A02 AC-SEC-PLT-08
"""
import base64
import binascii
import os

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from config.security_settings import SecuritySettings

VERSION = "v1"
KEY_BYTES = 32
NONCE_BYTES = 12


class SecretCipherService:
    """
    @class SecretCipherService
    @story US-SEC01-016
    @subtask ST-SEC01-016-BE-01
    @owasp A02 AC-SEC-PLT-08
    In plain words: AES-256-GCM, a new random nonce for every call, an optional context (for example the user id)
    that is checked on decrypt so a blob cannot be moved to another record.
    @dependencies cryptography, SecuritySettings
    Class RTM: US-SEC01-016 | ST-SEC01-016-BE-01 | no contract | A02 AC-SEC-PLT-08
    """

    def __init__(self, settings: SecuritySettings | None = None) -> None:
        s = settings if settings is not None else SecuritySettings.from_environment()
        if s.secret_cipher_key is None:
            raise ValueError("secret cipher key is not set")
        self._aes = AESGCM(self._decode_key(s.secret_cipher_key.get_secret_value()))

    def encrypt(self, plain: str, context: str = "") -> str:
        """
        @method SecretCipherService.encrypt
        @story US-SEC01-016
        Returns `v1.<base64 of nonce, ciphertext and tag>`. The plain text is not in the result.
        """
        if not isinstance(plain, str):
            raise ValueError("plain text must be text")
        nonce = os.urandom(NONCE_BYTES)
        sealed = self._aes.encrypt(nonce, plain.encode("utf-8"), context.encode("utf-8"))
        return f"{VERSION}." + base64.urlsafe_b64encode(nonce + sealed).decode("ascii")

    def decrypt(self, blob: str, context: str = "") -> str:
        """
        @method SecretCipherService.decrypt
        @story US-SEC01-016
        Returns the plain text, or raises ValueError("cannot decrypt") for any damaged, foreign or moved blob
        (the reason is not given).
        """
        try:
            version, _, body = blob.partition(".")
            if version != VERSION:
                raise ValueError("version")
            raw = base64.urlsafe_b64decode(body.encode("ascii"))
            nonce, sealed = raw[:NONCE_BYTES], raw[NONCE_BYTES:]
            return self._aes.decrypt(nonce, sealed, context.encode("utf-8")).decode("utf-8")
        except (ValueError, TypeError, AttributeError, binascii.Error, InvalidTag, UnicodeError):
            raise ValueError("cannot decrypt") from None

    @staticmethod
    def _decode_key(text: str) -> bytes:
        try:
            key = base64.urlsafe_b64decode(text.strip().replace("+", "-").replace("/", "_").encode("ascii"))
        except (ValueError, binascii.Error):
            raise ValueError("secret cipher key must be base64 text") from None
        if len(key) != KEY_BYTES:
            raise ValueError("secret cipher key must be 32 bytes")
        return key
