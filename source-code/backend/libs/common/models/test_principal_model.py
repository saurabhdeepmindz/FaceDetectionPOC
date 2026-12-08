"""
@file     libs/common/models/test_principal_model.py
@module   Access control
@description
  unit tests of Principal.
  In plain words: unit tests of Principal.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/models/test_principal_model.py
@lld-synced v0.1
@status   built
@story    US-SEC01-001
@subtask  ST-SEC01-001-BE-01
"""

import dataclasses

import pytest

from libs.common.models.principal_model import Principal


class TestPrincipalModel:
    """
    @class TestPrincipalModel
    @story US-SEC01-001
    @subtask ST-SEC01-001-BE-01
    In plain words: the tests of Principal, the caller identity that every guard hands on.
    """

    def test_key_principal_is_key_not_user(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: a caller who came in with an API key is a key caller and not a user.
        """
        principal = Principal(kind="key", subject_id="key-1", tenant_id="t-1", scopes=frozenset({"faces:write"}))
        assert principal.is_key() is True
        assert principal.is_user() is False

    def test_user_principal_is_user_not_key(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: a caller who came in with a session is a user and not a key caller.
        """
        principal = Principal(kind="user", subject_id="u-1", tenant_id="t-1", role=20001)
        assert principal.is_user() is True
        assert principal.is_key() is False

    def test_has_scope_true_only_for_granted_scope(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: a key may do only what its scope list names; anything else is no.
        """
        principal = Principal(kind="key", subject_id="key-1", tenant_id="t-1", scopes=frozenset({"faces:write"}))
        assert principal.has_scope("faces:write") is True
        assert principal.has_scope("faces:delete") is False
        assert principal.has_scope("") is False

    def test_user_has_no_key_scope(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: a user never passes a key scope check, even with a made-up scope name.
        """
        principal = Principal(kind="user", subject_id="u-1", tenant_id="t-1", role=20001)
        assert principal.has_scope("faces:write") is False

    def test_unknown_kind_is_refused(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-02
        In plain words: a caller of an unknown kind cannot be built, so it can never pass a guard.
        """
        with pytest.raises(ValueError):
            Principal(kind="admin", subject_id="x", tenant_id="t-1")

    def test_principal_cannot_be_changed_after_creation(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-02
        In plain words: once a guard has made the caller identity, nothing downstream can widen it.
        """
        principal = Principal(kind="key", subject_id="key-1", tenant_id="t-1")
        with pytest.raises(dataclasses.FrozenInstanceError):
            principal.tenant_id = "t-2"  # type: ignore[misc]
