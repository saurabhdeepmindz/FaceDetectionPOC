"""
@file     libs/accounts/services/test_mfa_secret_cipher_service.py
@module   Session and credentials
@description
  Unit tests of the app-secret cipher.
  In plain words: round trip, no plain text, one person's blob does not open for another, compatible with MfaService.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/test_mfa_secret_cipher_service.py
@lld-synced v0.1
@status   built
@story    US-LGN01-009
@subtask  ST-LGN01-009-BE-04
@contract C-LGN01-09
@owasp   A02 AC-SEC-LGN-01-14
"""
import uuid

import pytest
from pydantic import SecretStr

from config.security_settings import SecuritySettings
from libs.accounts.services.mfa_secret_cipher_service import MfaSecretCipher
from libs.common import SecretCipherService

A, B = uuid.uuid4(), uuid.uuid4()
SEED = "JBSWY3DPEHPK3PXP"
KEY = "MDEyMzQ1Njc4OWFiY2RlZjAxMjM0NTY3ODlhYmNkZWY="  # a test-only key of 32 bytes


def _cipher():
    return MfaSecretCipher(SecretCipherService(SecuritySettings(environment="test", secret_cipher_key=SecretStr(KEY))))


class TestMfaSecretCipher:
    def test_round_trip_and_no_plain_text(self):
        """@tc TC-LGN01-009-J01"""
        c = _cipher()
        blob = c.encrypt(SEED, A)
        assert SEED not in blob and c.decrypt(blob, A) == SEED

    def test_a_blob_of_one_person_is_refused_for_another(self):
        """@tc TC-LGN01-009-S01"""
        c = _cipher()
        with pytest.raises(ValueError):
            c.decrypt(c.encrypt(SEED, A), B)

    def test_a_damaged_blob_is_refused(self):
        """@tc TC-LGN01-009-S01"""
        with pytest.raises(ValueError):
            _cipher().decrypt("not-a-blob", A)

    def test_the_same_secret_seals_to_a_new_text_each_time(self):
        """@tc TC-LGN01-009-J01"""
        c = _cipher()
        assert c.encrypt(SEED, A) != c.encrypt(SEED, A)
