"""
@file     libs/recognition/models/template_index_model.py
@module   Device API: recognition
@description
  A read-only row of the search view: a face template joined to its employee.
  In plain words: it is a view of the same two tables, so nothing is copied and nothing needs cleaning when a template is deleted; no migration.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/recognition/models/template_index_model.py
@lld-synced v0.1
@status   built
@story    US-API02-004
@subtask  ST-API02-004-BE-01
"""
from collections.abc import Mapping
from dataclasses import dataclass

from libs.recognition.repositories.vector_search.contract import Candidate


@dataclass(frozen=True)
class TemplateIndexRow:
    """
    @class TemplateIndexRow
    @story US-API02-004
    @subtask ST-API02-004-BE-01
    In plain words: the columns the search reads from `face_templates` joined to `employees` (tenant, group, employee, outside id, current, active) and the
    similarity of one hit. It has no table of its own; the row is built from a result row of the search statement and cannot be changed.
    @dependencies Candidate
    Class RTM: US-API02-004 | ST-API02-004-BE-01 | no contract
    """

    employee_id: str
    external_user_id: str
    similarity: float

    @classmethod
    def from_row(cls, row: Mapping | tuple) -> "TemplateIndexRow":
        """
        @method TemplateIndexRow.from_row
        @story US-API02-004
        Reads `(id, external_user_id, similarity)` as the nearest-search statement returns them, by name or by position.
        """
        if isinstance(row, Mapping):
            ident, outside, score = row["id"], row["external_user_id"], row["similarity"]
        else:
            ident, outside, score = row[0], row[1], row[2]
        return cls(str(ident), str(outside), float(score))

    def to_candidate(self) -> Candidate:
        """
        @method TemplateIndexRow.to_candidate
        @story US-API02-004
        """
        return Candidate(self.employee_id, self.external_user_id, self.similarity)
