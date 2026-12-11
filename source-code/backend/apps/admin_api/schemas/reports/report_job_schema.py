"""
@file     apps/admin_api/schemas/reports/report_job_schema.py
@module   Reports
@description
  The bodies of the report job and report schedule routes.
  In plain words: a report job takes `type`, `from`, `to` and an optional `gate`; a schedule takes `type`, `every`, `days` and an optional `gate`. A field that is not named is refused; the tenant is never in the body.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.2.md
@pseudo-source none (R120)
@lld-synced v0.2
@status   built
@story    US-API06-013
@subtask  ST-API06-013-BE-07
@owasp    A03
"""
from pydantic import ConfigDict, Field, StrictInt, StrictStr

from libs.common import StrictRequestModel


class ReportJobSchema(StrictRequestModel):
    """
    @class ReportJobSchema
    @story US-API06-013
    @subtask ST-API06-013-BE-07
    In plain words: `type`, `from`, `to`, optional `gate`.
    """

    model_config = ConfigDict(populate_by_name=True, extra="forbid")

    type: StrictStr = Field(min_length=1, max_length=32)
    from_day: StrictStr | None = Field(default=None, alias="from", max_length=10)
    to_day: StrictStr | None = Field(default=None, alias="to", max_length=10)
    gate: StrictStr | None = Field(default=None, max_length=100)

    def as_query(self) -> dict[str, str | None]:
        return {"type": self.type, "from": self.from_day, "to": self.to_day, "gate": self.gate}


class ReportScheduleSchema(StrictRequestModel):
    """
    @class ReportScheduleSchema
    @story US-API06-013
    @subtask ST-API06-013-BE-07
    In plain words: `type`, `every` (daily, weekly or monthly), `days` (1 to 31) and an optional `gate`.
    """

    type: StrictStr = Field(min_length=1, max_length=32)
    every: StrictStr = Field(min_length=1, max_length=8)
    days: StrictInt
    gate: StrictStr | None = Field(default=None, max_length=100)

    def as_query(self) -> dict[str, object]:
        return {"type": self.type, "every": self.every, "days": self.days, "gate": self.gate}
