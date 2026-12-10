"""
@file     scripts/test_dashboard_speed_check.py
@module   Tenant dashboard
@description  Tests of the dashboard speed script that need no database: it makes only counts and times, one tenant, and cleans up.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN01-006
@subtask  ST-TEN01-006-BE-11
"""
from pathlib import Path

from scripts import dashboard_speed_check as speed


class TestDashboardSpeedCheck:
    def test_the_seed_makes_counts_and_times_only(self):
        """@tc TC-TEN01-006-S01"""
        sql = str(speed.SEED).lower()
        for forbidden in ("embedding", "image", "photo", "template", "full_name", "password", "key_hash"):
            assert forbidden not in sql.replace("photos_count", "")
        assert "check_log" in sql and "timings_ms" in sql

    def test_it_uses_one_made_up_tenant_and_removes_it(self):
        """@tc TC-TEN01-006-S02"""
        source = Path(speed.__file__).read_text(encoding="utf-8")
        assert "DELETE FROM check_log WHERE tenant_id" in source and "DELETE FROM tenants WHERE id" in source and "finally:" in source

    def test_it_reads_the_database_addresses_from_the_environment_only(self):
        """@tc TC-TEN01-006-S03"""
        source = Path(speed.__file__).read_text(encoding="utf-8")
        assert 'os.environ["FDAPI_PG_OWNER_URL"]' in source and "postgresql" not in source.replace("PostgreSQL", "").lower().replace("real postgresql", "")
