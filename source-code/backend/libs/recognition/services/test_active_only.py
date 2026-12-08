"""
@file     libs/recognition/services/test_active_only.py
@module   Input handling
@description
  Integrator developer is sure a deactivated employee is never recognised.
  In plain words: Integrator developer is sure a deactivated employee is never recognised. Enrol, deactivate, then verify and identify must find nothing; the search SQL also filters on active.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/recognition/services/test_active_only.py
@lld-synced v0.1
@status   built
@story    US-API02-005
@subtask  ST-API02-005-BE-02
"""

from dataclasses import replace

from libs.recognition.repositories.vector_search.database import NEAREST_SQL, ONE_SQL
from tests.security.helpers.enroll_app_kit import build


class TestActiveOnly:
    """
    @class TestActiveOnly
    @story US-API02-005
    @subtask ST-API02-005-BE-02
    In plain words: a person who is switched off is never recognised, by verify or by identify.
    """

    def test_deactivated_never_recognised(self):
        """
        @tc TC-API02-005-J01
        @story US-API02-005
        """
        kit = build()
        assert kit.enrol().status_code == 200
        assert kit.identify().json()["data"]["matched"] is True
        for key, row in list(kit.employees.rows.items()):
            kit.employees.rows[key] = replace(row, active=False)
        assert kit.identify().json()["data"]["matched"] is False
        refused = kit.verify()
        assert refused.status_code >= 400 and not (refused.json().get("data") or {}).get("matched")

    def test_search_sql_filters_active_and_current(self):
        """
        @tc TC-API02-005-J01
        @story US-API02-005
        """
        for sql in (str(NEAREST_SQL), str(ONE_SQL)):
            assert "e.is_active" in sql and "t.is_current" in sql
