"""
@file     tests/migrations/test_delete_tenant_migration.py
@module   Tenant lifecycle
@description
  Tests of migration 0040: hard-delete database function delete_tenant_hard(uuid).
  In plain words: checks the chain links 0039 to 0040 and the generated PostgreSQL function deletes every child table before deleting the tenant row itself.
@author   Project team
@version  0.1.0
@status   built
@story    US-PLT01-016
@subtask  ST-PLT01-016-BE-01
"""
from tests.migrations.schema_parity_helper import load_migration

FILE = "0040_delete_tenant_function.py"


def test_the_chain_links_0039_to_0040():
    """@tc TC-PLT01-016-C01"""
    m = load_migration(FILE)
    assert (m.revision, m.down_revision) == ("0040", "0039")


def test_delete_function_removes_children_then_tenant_and_keeps_audit_log():
    """@tc TC-PLT01-016-C02"""
    sql = load_migration(FILE)._delete_function()
    assert "CREATE OR REPLACE FUNCTION delete_tenant_hard(p_tenant uuid) RETURNS integer" in sql
    assert "SECURITY DEFINER SET search_path = public, pg_temp" in sql
    for table in ("admin_sessions", "reset_requests", "group_gate_limits", "report_jobs", "deletion_records", "face_templates", "employees", "admin_users", "sites"):
        assert f"DELETE FROM {table} " in sql
    assert sql.rindex("DELETE FROM tenants WHERE id = p_tenant") > sql.rindex("DELETE FROM admin_users ")
    assert "DELETE FROM audit_log" not in sql
