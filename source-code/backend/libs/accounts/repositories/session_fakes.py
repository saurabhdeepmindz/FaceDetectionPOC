"""
@file     libs/accounts/repositories/session_fakes.py
@module   Session and credentials
@description
  Stand-in of an async database session for repository unit tests.
  In plain words: records statements so tests can check them without a database.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/repositories/session_fakes.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014, US-SEC01-015
@subtask  ST-SEC01-014-BE-02
"""
class FakeResult:
    def __init__(self, value, rowcount):
        self._value = value
        self.rowcount = rowcount

    def scalar_one_or_none(self):
        return self._value

    def scalars(self):
        return self

    def all(self):
        return list(self._value or [])


class FakeAsyncSession:
    """
    @class FakeAsyncSession
    @story US-SEC01-014, US-SEC01-015
    @subtask ST-SEC01-014-BE-02
    In plain words: records each statement and returns the answer the test set; no database is touched.
    @dependencies none
    Class RTM: US-SEC01-014, US-SEC01-015 | ST-SEC01-014-BE-02 | no contract
    """

    def __init__(self, value=None, rowcount=1):
        self.value = value
        self.rowcount = rowcount
        self.statements = []
        self.added = []
        self.flushed = False

    async def execute(self, stmt):
        self.statements.append(stmt)
        return FakeResult(self.value, self.rowcount)

    def add(self, obj):
        self.added.append(obj)

    async def flush(self):
        self.flushed = True

    def last_sql(self):
        from sqlalchemy.dialects import postgresql
        return str(self.statements[-1].compile(dialect=postgresql.dialect()))

    def last_params(self):
        from sqlalchemy.dialects import postgresql
        return self.statements[-1].compile(dialect=postgresql.dialect()).params
