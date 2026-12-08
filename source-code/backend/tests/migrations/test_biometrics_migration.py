"""
@file     tests/migrations/test_biometrics_migration.py
@module   Device API: enrolment
@description
  Upgrade, downgrade, upgrade check of migration 0011 (employees, face_templates) and its place in the chain.
  In plain words: the biometrics tables can be created, removed and created again; one current face per person.
@story    US-API01-004
@subtask  ST-API01-004-BE-11
"""
import importlib.util
import uuid
from pathlib import Path

import pytest
from alembic.migration import MigrationContext
from alembic.operations import Operations
from sqlalchemy import create_engine, inspect, text
from sqlalchemy.exc import IntegrityError

ROOT = Path(__file__).resolve().parents[2] / "migrations" / "versions"


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, next(ROOT.glob(f"{name[1:]}_*.py")))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _db():
    engine = create_engine("sqlite://")
    return engine


def test_up_down_up_on_a_database_with_the_tenants_table():
    """
    @story US-API01-004
    @subtask ST-API01-004-BE-11
    In plain words: the two tables appear, disappear and appear again.
    """
    base, bio = _load("m0000"), _load("m0011")
    with _db().begin() as c, Operations.context(MigrationContext.configure(c)):
        base.upgrade()
        bio.upgrade()
        assert {"employees", "face_templates"} <= set(inspect(c).get_table_names())
        assert {col["name"] for col in inspect(c).get_columns("employees")} >= {"tenant_id", "group_id", "external_user_id", "metadata", "is_active"}
        bio.downgrade()
        assert not {"employees", "face_templates"} & set(inspect(c).get_table_names())
        bio.upgrade()
        assert "face_templates" in inspect(c).get_table_names()


def test_chain_position_and_columns_match_the_vector_search_statements():
    """
    @story US-API01-004
    @subtask ST-API01-004-BE-11
    In plain words: the migration follows 0004 and has every column the search statements read.
    """
    bio = _load("m0011")
    assert (bio.revision, bio.down_revision) == ("0011", "0004")
    from libs.recognition.repositories.vector_search import database as search

    sql = str(search.NEAREST_SQL) + str(search.ONE_SQL)
    base, mod = _load("m0000"), bio
    with _db().begin() as c, Operations.context(MigrationContext.configure(c)):
        base.upgrade()
        mod.upgrade()
        have = {"t": {x["name"] for x in inspect(c).get_columns("face_templates")}, "e": {x["name"] for x in inspect(c).get_columns("employees")}}
    for alias, col in [("t", "embedding"), ("t", "tenant_id"), ("t", "is_current"), ("t", "employee_id"),
                       ("e", "group_id"), ("e", "is_active"), ("e", "external_user_id"), ("e", "tenant_id"), ("e", "id")]:
        assert f"{alias}.{col}" in sql and col in have[alias]


def test_second_current_face_for_one_person_is_refused_but_history_is_allowed():
    """
    @story US-API01-004
    @subtask ST-API01-004-BE-11
    In plain words: only one row per person may be current; older rows are kept as not current.
    """
    base, bio = _load("m0000"), _load("m0011")
    tenant, emp = str(uuid.uuid4()), str(uuid.uuid4())
    with _db().connect() as c:
        with Operations.context(MigrationContext.configure(c)):
            base.upgrade()
            bio.upgrade()
        c.execute(text("INSERT INTO tenants (id, name) VALUES (:t, 'a')"), {"t": tenant})
        c.execute(text("INSERT INTO employees (id, tenant_id, group_id, external_user_id, full_name, metadata) VALUES (:e, :t, 'g', 'u1', 'N', '{}')"),
                  {"e": emp, "t": tenant})
        ins = text("INSERT INTO face_templates (id, tenant_id, employee_id, version, embedding, model_version, quality, is_current) "
                   "VALUES (:i, :t, :e, :v, '[]', 'm', '{}', :cur)")
        c.execute(ins, {"i": str(uuid.uuid4()), "t": tenant, "e": emp, "v": 1, "cur": False})
        c.execute(ins, {"i": str(uuid.uuid4()), "t": tenant, "e": emp, "v": 2, "cur": True})
        with pytest.raises(IntegrityError):
            c.execute(ins, {"i": str(uuid.uuid4()), "t": tenant, "e": emp, "v": 3, "cur": True})
