"""
@file     tests/security/test_infrastructure_evidence.py
@module   Configuration and delivery
@description
  checks the storage and transport evidence file: encryption at rest on, key in a key service, TLS minimum, AES-256 named.
  In plain words: checks the storage and transport evidence file: encryption at rest on, key in a key service, TLS minimum, AES-256 named.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_infrastructure_evidence.py
@lld-synced v0.1
@status   built
@story    US-SEC01-020
@subtask  ST-SEC01-020-BE-04
"""
import json
from pathlib import Path

import pytest

EVIDENCE_PATH = Path(__file__).resolve().parents[4] / "docs" / "modules" / "SEC" / "evidence" / "infrastructure-evidence.json"
ALLOWED_TLS = ("1.2", "1.3")


class InfrastructureEvidenceCheck:
    """
    @class InfrastructureEvidenceCheck
    @story US-SEC01-020
    @subtask ST-SEC01-020-BE-04
    @owasp A02 AC-SEC-PLT-06
    In plain words: reads the evidence file and lists every field that is missing or not in the required state.
    @dependencies none
    Class RTM: US-SEC01-020 | ST-SEC01-020-BE-04 | no contract | A02 AC-SEC-PLT-06
    """

    def verify(self, evidence: dict) -> list[str]:
        """
        @method InfrastructureEvidenceCheck.verify
        @story US-SEC01-020
        Step 1: fail when storage encryption is off, the key is not in the key service, the TLS minimum
        is below 1.2 or the algorithm is not AES-256; a missing field is a failure.
        """
        problems: list[str] = []
        storage, keys = evidence.get("storage") or {}, evidence.get("keys") or {}
        if storage.get("encryption_at_rest") is not True:
            problems.append("storage.encryption_at_rest is missing or off")
        if storage.get("backups_encrypted") is not True:
            problems.append("storage.backups_encrypted is missing or off")
        if storage.get("algorithm") != "AES-256":
            problems.append("storage.algorithm is missing or not AES-256")
        if keys.get("held_in") != "key-service" or keys.get("held_in_repository") is not False:
            problems.append("keys are not held in the key service")
        if (evidence.get("transport") or {}).get("tls_minimum") not in ALLOWED_TLS:
            problems.append("transport.tls_minimum is missing or below 1.2")
        return problems


def _good() -> dict:
    return json.loads(EVIDENCE_PATH.read_text(encoding="utf-8"))


class TestInfrastructureEvidence:
    """
    @class TestInfrastructureEvidence
    @story US-SEC01-020
    @subtask ST-SEC01-020-BE-04
    In plain words: the evidence file shows encryption at rest and a key service, and the check bites.
    """

    def test_evidence_file_shows_encryption_and_key_service(self):
        """
        @tc TC-SEC01-020-S02
        @story US-SEC01-020
        @ac AC-SEC01-020-02
        In plain words: the real evidence file passes every check.
        """
        assert InfrastructureEvidenceCheck().verify(_good()) == []

    @pytest.mark.parametrize(
        ("path", "value", "message"),
        [
            (("storage", "encryption_at_rest"), False, "storage.encryption_at_rest is missing or off"),
            (("storage", "backups_encrypted"), False, "storage.backups_encrypted is missing or off"),
            (("storage", "algorithm"), "AES-128", "storage.algorithm is missing or not AES-256"),
            (("keys", "held_in"), "application-config", "keys are not held in the key service"),
            (("keys", "held_in_repository"), True, "keys are not held in the key service"),
            (("transport", "tls_minimum"), "1.0", "transport.tls_minimum is missing or below 1.2"),
        ],
    )
    def test_field_off_is_reported(self, path, value, message):
        """
        @tc TC-SEC01-020-S02
        @story US-SEC01-020
        @ac AC-SEC01-020-02
        In plain words: each field that is switched off or weakened makes the check fail.
        """
        evidence = _good()
        evidence[path[0]][path[1]] = value
        assert InfrastructureEvidenceCheck().verify(evidence) == [message]

    def test_missing_section_is_reported(self):
        """
        @tc TC-SEC01-020-S02
        @story US-SEC01-020
        @ac AC-SEC01-020-02
        In plain words: an evidence file with no sections at all fails on every field.
        """
        assert len(InfrastructureEvidenceCheck().verify({})) == 5
