"""
@file     migrations/rls_helper.py
@module   Access control
@description
  switches row-level security on and adds the tenant_isolation policy (every epic's migration calls it).
  In plain words: one call per tenant table makes the database keep tenants apart, under the repository filter.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/migrations/rls_helper.py
@lld-synced v0.1
@status   built
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-07
"""

import re

_TABLE = re.compile(r"[a-z][a-z0-9_]{0,62}")
_CONDITION = "tenant_id::text = current_setting('app.tenant_id', true)"
PLATFORM_ROLE = "fdapi_platform"


def _checked(table: object) -> str:
    if not isinstance(table, str) or _TABLE.fullmatch(table) is None:
        raise ValueError("table name must be plain lower-case letters, digits and underscore")
    return table


class RlsHelper:
    """
    @class RlsHelper
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-07
    @owasp A01 AC-SEC-PLT-02
    In plain words: switches row-level security on and adds the tenant_isolation policy (every epic's migration calls it).
    @dependencies none
    Class RTM: US-SEC01-002 | ST-SEC01-002-BE-07 | no contract | A01 AC-SEC-PLT-02
    """

    def enable_for_table(self, op, table):
        """
        @method RlsHelper.enable_for_table
        @story US-SEC01-002
        Row-level security is the second lock under the repository filter. It is forced (also for the table owner)
        and the policy matches `tenant_id` to `app.tenant_id`, which is empty when nothing was bound, so no rows.
        The audited platform role gets its own wider policy. Call from `upgrade()`; the table name is checked first.
        """
        name = _checked(table)
        op.execute(f"ALTER TABLE {name} ENABLE ROW LEVEL SECURITY")
        op.execute(f"ALTER TABLE {name} FORCE ROW LEVEL SECURITY")
        op.execute(f"CREATE POLICY tenant_isolation ON {name} USING ({_CONDITION}) WITH CHECK ({_CONDITION})")
        op.execute(f"CREATE POLICY platform_access ON {name} TO {PLATFORM_ROLE} USING (true) WITH CHECK (true)")

    def disable_for_table(self, op, table):
        """
        @method RlsHelper.disable_for_table
        @story US-SEC01-002
        The matching `downgrade()` step: removes both policies and switches row-level security off.
        """
        name = _checked(table)
        op.execute(f"DROP POLICY IF EXISTS platform_access ON {name}")
        op.execute(f"DROP POLICY IF EXISTS tenant_isolation ON {name}")
        op.execute(f"ALTER TABLE {name} NO FORCE ROW LEVEL SECURITY")
        op.execute(f"ALTER TABLE {name} DISABLE ROW LEVEL SECURITY")
