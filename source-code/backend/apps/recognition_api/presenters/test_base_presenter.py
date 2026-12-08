"""
@file     apps/recognition_api/presenters/test_base_presenter.py
@module   Audit and logging
@description
  Unit tests of BasePresenter.
  In plain words: a reply holds listed fields only and never a sensitive one.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/presenters/test_base_presenter.py
@lld-synced v0.1
@status   built
@story    US-SEC01-017
@subtask  ST-SEC01-017-BE-03
"""
from types import SimpleNamespace

from apps.recognition_api.presenters.base_presenter import BasePresenter


class TestBasePresenter:
    """
    @class TestBasePresenter
    @story US-SEC01-017
    @subtask ST-SEC01-017-BE-03
    In plain words: the tests of this piece.
    """

    def test_only_listed_fields_are_returned(self):
        """
        @tc -
        @story US-SEC01-017
        In plain words: a field not on the list is left out even when the model holds it.
        """
        model = {"id": "e1", "status": "active", "internal_note": "x"}
        assert BasePresenter().present(model, ["id", "status"]) == {"id": "e1", "status": "active"}

    def test_sensitive_field_is_left_out_even_when_listed(self):
        """
        @tc -
        @story US-SEC01-017
        In plain words: a listed password hash or face template is still dropped, at any depth.
        """
        model = {"id": "e1", "password_hash": "h", "detail": {"face_template": [0.1], "ok": 1}}
        out = BasePresenter().present(model, ["id", "password_hash", "detail"])
        assert out == {"id": "e1", "detail": {"ok": 1}}

    def test_objects_and_missing_fields(self):
        """
        @tc -
        @story US-SEC01-017
        In plain words: an object works like a mapping; a listed field it lacks is simply absent.
        """
        obj = SimpleNamespace(id="u1", role=1)
        assert BasePresenter().present(obj, ["id", "role", "absent"]) == {"id": "u1", "role": 1}

    def test_present_many_and_no_change_to_input(self):
        """
        @tc -
        @story US-SEC01-017
        In plain words: a list is shaped item by item and the original data is not touched.
        """
        rows = [{"id": 1, "token": "t"}, {"id": 2, "token": "t"}]
        assert BasePresenter().present_many(rows, ["id", "token"]) == [{"id": 1}, {"id": 2}]
        assert rows[0]["token"] == "t"
