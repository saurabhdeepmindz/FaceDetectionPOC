"""
@file     libs/recognition/models/test_template_index_model.py
@module   Device API: recognition
@description
  Tests of the read-only search row.
  In plain words: a result row of the search statement becomes a row object and then a candidate.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/recognition/models/test_template_index_model.py
@lld-synced v0.1
@status   built
@story    US-API02-004
@subtask  ST-API02-004-BE-01
"""
import dataclasses
import uuid

import pytest

from libs.recognition.models.template_index_model import TemplateIndexRow


class TestTemplateIndexRow:
    """
    @class TestTemplateIndexRow
    @story US-API02-004
    @subtask ST-API02-004-BE-01
    In plain words: the tests of this piece (supporting, no TC id).
    """

    def test_a_row_by_name_or_position_becomes_a_candidate(self):
        """
        @tc -
        @story US-API02-004
        """
        key = uuid.uuid4()
        by_name = TemplateIndexRow.from_row({"id": key, "external_user_id": "E-1", "similarity": 0.93})
        by_place = TemplateIndexRow.from_row((key, "E-1", 0.93))
        assert by_name == by_place and by_name.employee_id == str(key)
        candidate = by_name.to_candidate()
        assert (candidate.external_user_id, candidate.similarity) == ("E-1", 0.93)

    def test_the_row_cannot_be_changed(self):
        """
        @tc -
        @story US-API02-004
        """
        row = TemplateIndexRow("a", "b", 0.5)
        with pytest.raises(dataclasses.FrozenInstanceError):
            row.similarity = 1.0  # type: ignore[misc]

    def test_a_row_missing_a_column_is_refused(self):
        """
        @tc -
        @story US-API02-004
        """
        with pytest.raises(KeyError):
            TemplateIndexRow.from_row({"id": "a", "external_user_id": "b"})
