"""
@file     apps/admin_api/schemas/auth/test_approve_reset_schema.py
@module   Admin API
@description
  Tests of the approval values.
  In plain words: good and bad request ids and keys.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-011
@subtask  ST-LGN01-011-BE-02
@contract C-LGN01-11
@owasp   A04 AC-SEC-LGN-01-11
"""
import uuid

import pytest
from pydantic import ValidationError

from apps.admin_api.schemas.auth.approve_reset_schema import ApproveResetSchema

ID = uuid.uuid4()


class TestApproveResetSchema:
    def test_good_values(self):
        """@tc TC-LGN01-011-J01"""
        assert ApproveResetSchema(request_id=str(ID), idempotency_key="abcd-1234_EF").request_id == ID

    @pytest.mark.parametrize("bad", ["", "short", "a" * 129, "has space 1234", "new\nline123", "caf\u00e9-1234"])
    def test_a_key_of_another_form_is_refused(self, bad):
        """@tc TC-LGN01-011-E01"""
        with pytest.raises(ValidationError):
            ApproveResetSchema(request_id=str(ID), idempotency_key=bad)

    def test_a_request_id_that_is_not_an_identifier_is_refused(self):
        """@tc TC-LGN01-011-E01"""
        for bad in ("1", "../x", "", None):
            with pytest.raises(ValidationError):
                ApproveResetSchema(request_id=bad, idempotency_key="abcd-1234")
