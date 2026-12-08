"""
@file     apps/admin_api/schemas/common/page_query_schema.py
@module   Input handling
@description
  The query of every admin list: `limit`, `cursor` and `sort`, with the sort names and filters each list epic allows.
  In plain words: one shared page query; a list epic extends it with its own allowed names and gets 400 for anything else.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/admin_api/schemas/common/page_query_schema.py
@lld-synced v0.1
@status   built
@story    US-SEC01-005
@subtask  ST-SEC01-005-BE-06
@owasp   A03 AC-SEC-PLT-16
"""

from libs.common import ListQueryModel


class PageQuerySchema(ListQueryModel):
    """
    @class PageQuerySchema
    @story US-SEC01-005
    @subtask ST-SEC01-005-BE-06
    @owasp A03 AC-SEC-PLT-16
    In plain words: the page query of the admin API. A list epic subclasses it, sets `ALLOWED_SORT` and
    `ALLOWED_FILTERS`, and declares each filter as a field; a route reads it with `PageQuerySchema.from_query(params)`.
    Nothing is allowed until a subclass allows it.
    @dependencies ListQueryModel
    Class RTM: US-SEC01-005 | ST-SEC01-005-BE-06 | no contract | A03 AC-SEC-PLT-16
    """
