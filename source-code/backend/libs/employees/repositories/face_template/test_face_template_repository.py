"""
@file     libs/employees/repositories/face_template/test_face_template_repository.py
@module   Device API: enrolment
@description
  Tests of the face template model and repository (statements checked, no database).
  In plain words: only a vector is kept, one face is current, the old one is retired first, a wrong size is refused.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/employees/repositories/face_template/test_face_template_repository.py
@lld-synced v0.1
@status   built
@story    US-API01-004
@subtask  ST-API01-004-BE-09
"""
import asyncio
import uuid

import pytest
from sqlalchemy.dialects import postgresql

from libs.employees.models.face_template_model import FaceTemplateModel
from libs.employees.repositories.face_template import DatabaseFaceTemplateRepository

EMP = str(uuid.uuid4())
TENANT = uuid.uuid4()


class _Result:
    def __init__(self, value):
        self.value = value

    def scalar_one_or_none(self):
        return self.value

    scalar_one = scalar_one_or_none


class _Session:
    def __init__(self, *values):
        self.values, self.statements, self.added, self.flushed = list(values), [], [], 0

    async def execute(self, stmt):
        self.statements.append(stmt)
        return _Result(self.values.pop(0) if self.values else None)

    def add(self, obj):
        self.added.append(obj)

    async def flush(self):
        self.flushed += 1

    def sql(self, i):
        return str(self.statements[i].compile(dialect=postgresql.dialect()))


class TestFaceTemplateRepository:
    """
    @class TestFaceTemplateRepository
    @story US-API01-004
    @subtask ST-API01-004-BE-09
    In plain words: the tests of this piece (supporting, no TC id).
    """

    def test_table_holds_a_vector_and_no_photo(self):
        """
        @tc -
        @story US-API01-004
        """
        cols = set(FaceTemplateModel.__table__.columns.keys())
        assert {"embedding", "is_current", "version", "tenant_id", "employee_id", "model_version", "quality"} <= cols
        assert not {"photo", "image", "picture", "image_bytes", "photo_url"} & cols

    def test_one_current_face_per_person_is_a_unique_partial_index(self):
        """
        @tc -
        @story US-API01-004
        """
        index = next(i for i in FaceTemplateModel.__table__.indexes if i.name == "uq_face_templates_one_current")
        assert index.unique and [c.name for c in index.columns] == ["employee_id"]
        assert "is_current" in str(index.dialect_options["postgresql"]["where"])

    def test_retire_with_no_current_face_returns_none_and_writes_nothing(self):
        """
        @tc -
        @story US-API01-004
        """
        session = _Session(None)
        assert asyncio.run(DatabaseFaceTemplateRepository().retire_current(session, EMP)) is None
        assert len(session.statements) == 1

    def test_retire_switches_the_current_row_off_and_returns_its_version(self):
        """
        @tc -
        @story US-API01-004
        """
        session = _Session(3)
        assert asyncio.run(DatabaseFaceTemplateRepository().retire_current(session, EMP)) == 3
        assert session.sql(1).startswith("UPDATE face_templates SET is_current=%(is_current)s")
        assert "is_current IS true" in session.sql(1)

    def test_add_takes_the_tenant_from_the_employee_row_and_the_next_version(self):
        """
        @tc -
        @story US-API01-004
        """
        session = _Session(TENANT, 3)
        version = asyncio.run(DatabaseFaceTemplateRepository().add_current(session, EMP, (0.5,) * 512, "auraface-1", {"q": 1}))
        assert version == 4 and session.flushed == 1
        row = session.added[0]
        assert (row.tenant_id, row.version, row.is_current, row.model_version) == (TENANT, 4, True, "auraface-1")
        assert len(row.embedding) == 512 and "FROM employees" in session.sql(0)

    def test_first_face_is_version_one(self):
        """
        @tc -
        @story US-API01-004
        """
        session = _Session(TENANT, 0)
        assert asyncio.run(DatabaseFaceTemplateRepository().add_current(session, EMP, (0.1,) * 512, "m", {})) == 1

    @pytest.mark.parametrize("size", [0, 511, 513])
    def test_a_vector_of_the_wrong_size_is_refused_before_any_statement(self, size):
        """
        @tc -
        @story US-API01-004
        """
        session = _Session()
        with pytest.raises(ValueError):
            asyncio.run(DatabaseFaceTemplateRepository().add_current(session, EMP, (0.1,) * size, "m", {}))
        assert session.statements == []
