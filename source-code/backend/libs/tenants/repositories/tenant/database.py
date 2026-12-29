"""
@file     libs/tenants/repositories/tenant/database.py
@module   Tenant administration
@description
  TenantRepository (PostgreSQL).
  In plain words: the PostgreSQL version of the tenant store.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/libs/tenants/repositories/tenant/database.py
@lld-synced v0.1
@status   built
@story    US-PLT01-001
@subtask  ST-PLT01-001-BE-07
@contract C-PLT01-01
"""
import uuid

from sqlalchemy import case, delete, func, or_, select, text, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from libs.common import ConflictException
from libs.tenants.models.tenant_model import TenantModel
from libs.tenants.repositories.tenant.contract import TenantRepository

M = TenantModel
ESCAPE = "\\"
HARD_DELETE = text("SELECT delete_tenant_hard(:tenant)")
SQLITE_TABLES = text("SELECT name FROM sqlite_master WHERE type='table'")
SQLITE_USER_DELETES = (
    ("admin_sessions", text("DELETE FROM admin_sessions WHERE user_id IN (SELECT id FROM admin_users WHERE tenant_id = :t)")),
    ("invitation_links", text("DELETE FROM invitation_links WHERE user_id IN (SELECT id FROM admin_users WHERE tenant_id = :t)")),
    ("mfa_factors", text("DELETE FROM mfa_factors WHERE user_id IN (SELECT id FROM admin_users WHERE tenant_id = :t)")),
    ("password_history", text("DELETE FROM password_history WHERE user_id IN (SELECT id FROM admin_users WHERE tenant_id = :t)")),
    ("reset_requests", text("DELETE FROM reset_requests WHERE user_id IN (SELECT id FROM admin_users WHERE tenant_id = :t) OR approver_id IN (SELECT id FROM admin_users WHERE tenant_id = :t)")),
)
SQLITE_TENANT_DELETES = (
    ("group_gate_limits", text("DELETE FROM group_gate_limits WHERE tenant_id = :t")),
    ("report_jobs", text("DELETE FROM report_jobs WHERE tenant_id = :t")),
    ("report_schedules", text("DELETE FROM report_schedules WHERE tenant_id = :t")),
    ("deletion_records", text("DELETE FROM deletion_records WHERE tenant_id = :t")),
    ("upload_job_photos", text("DELETE FROM upload_job_photos WHERE tenant_id = :t")),
    ("upload_job_rows", text("DELETE FROM upload_job_rows WHERE tenant_id = :t")),
    ("upload_jobs", text("DELETE FROM upload_jobs WHERE tenant_id = :t")),
    ("face_templates", text("DELETE FROM face_templates WHERE tenant_id = :t")),
    ("employees", text("DELETE FROM employees WHERE tenant_id = :t")),
    ("evaluation_points", text("DELETE FROM evaluation_points WHERE tenant_id = :t")),
    ("evaluation_results", text("DELETE FROM evaluation_results WHERE tenant_id = :t")),
    ("evaluation_runs", text("DELETE FROM evaluation_runs WHERE tenant_id = :t")),
    ("check_log", text("DELETE FROM check_log WHERE tenant_id = :t")),
    ("usage_daily", text("DELETE FROM usage_daily WHERE tenant_id = :t")),
    ("usage_monthly", text("DELETE FROM usage_monthly WHERE tenant_id = :t")),
    ("allowance_warnings", text("DELETE FROM allowance_warnings WHERE tenant_id = :t")),
    ("devices", text("DELETE FROM devices WHERE tenant_id = :t")),
    ("api_keys", text("DELETE FROM api_keys WHERE tenant_id = :t")),
    ("parameter_values", text("DELETE FROM parameter_values WHERE tenant_id = :t")),
    ("parameter_requests", text("DELETE FROM parameter_requests WHERE tenant_id = :t")),
    ("tenant_policy", text("DELETE FROM tenant_policy WHERE tenant_id = :t")),
    ("tenant_limits", text("DELETE FROM tenant_limits WHERE tenant_id = :t")),
    ("tenant_features", text("DELETE FROM tenant_features WHERE tenant_id = :t")),
    ("idempotency_keys", text("DELETE FROM idempotency_keys WHERE tenant_id = :t")),
    ("admin_users", text("DELETE FROM admin_users WHERE tenant_id = :t")),
    ("sites", text("DELETE FROM sites WHERE tenant_id = :t")),
)


def _like(text: str) -> str:
    """The text as a contains-pattern with its own wildcards made plain."""
    plain = text.replace(ESCAPE, ESCAPE * 2).replace("%", ESCAPE + "%").replace("_", ESCAPE + "_")
    return f"%{plain.lower()}%"


class TenantDatabaseRepository(TenantRepository):
    """
    @class TenantDatabaseRepository
    @story US-PLT01-001
    @subtask ST-PLT01-001-BE-07
    @contract C-PLT01-01
    @owasp A03 AC-SEC-PLT-05-03
    @owasp A04 AC-SEC-PLT-05-04
    In plain words: every value is a bound parameter; the search text has its wildcards made plain; the status change is one conditional write.
    @dependencies TenantModel, TenantRepository
    Class RTM: US-PLT01-001 | ST-PLT01-001-BE-07 | C-PLT01-01 | A03 AC-SEC-PLT-05-03; A04 AC-SEC-PLT-05-04
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def list_page(self, search: str | None, status: str | None, offset: int, limit: int) -> tuple[list[TenantModel], int]:
        where = []
        if search:
            pattern = _like(search)
            where.append(or_(func.lower(M.name).like(pattern, escape=ESCAPE), func.lower(M.short_code).like(pattern, escape=ESCAPE)))
        if status:
            where.append(M.status == status)
        total = int((await self._session.execute(select(func.count()).select_from(M).where(*where))).scalar_one_or_none() or 0)
        page = select(M).where(*where).order_by(M.created_at.desc(), M.id).offset(offset).limit(limit)
        return list((await self._session.execute(page)).scalars().all()), total

    async def get_by_id(self, tenant_id: uuid.UUID) -> TenantModel | None:
        return (await self._session.execute(select(M).where(M.id == tenant_id))).scalar_one_or_none()

    async def get_by_short_code_ci(self, short_code: str) -> TenantModel | None:
        stmt = select(M).where(func.lower(M.short_code) == short_code.strip().lower())
        return (await self._session.execute(stmt)).scalar_one_or_none()

    async def insert(self, tenant: TenantModel) -> TenantModel:
        if tenant.short_code and await self.get_by_short_code_ci(tenant.short_code) is not None:
            raise ConflictException("short code is taken")
        tenant.id = tenant.id or uuid.uuid4()
        self._session.add(tenant)
        try:
            await self._session.flush()
        except IntegrityError as clash:  # the unique index closes the race of two calls at once
            raise ConflictException("short code is taken") from clash
        await self._session.refresh(tenant)  # loads the number the database gave, so the row can be read after the session closes
        return tenant

    async def set_keep_months(self, tenant_id: uuid.UUID, months: int) -> bool:
        moved = case((M.offboarded_at.is_not(None), M.offboarded_at + func.make_interval(0, months)), else_=M.usage_retain_until)
        stmt = update(M).where(M.id == tenant_id).values(keep_months=months, usage_retain_until=moved)
        return bool((await self._session.execute(stmt)).rowcount)

    async def update_status(self, tenant_id: uuid.UUID, current: str, target: str, keep_months: int = 12) -> bool:
        values: dict = {"status": target}
        if target == "offboarded":
            values.update(offboarded_at=func.now(), usage_retain_until=func.now() + func.make_interval(0, keep_months))
        stmt = update(M).where(M.id == tenant_id, M.status == current).values(**values)
        return bool((await self._session.execute(stmt)).rowcount)

    async def hard_delete(self, tenant_id: uuid.UUID) -> int:
        bind = getattr(self._session, "bind", None) or getattr(getattr(self._session, "sync_session", None), "bind", None)
        dialect = getattr(getattr(bind, "dialect", None), "name", None)
        if dialect != "sqlite":
            return int((await self._session.execute(HARD_DELETE, {"tenant": str(tenant_id)})).scalar_one())
        if await self.get_by_id(tenant_id) is None:
            return -1
        tables = {str(r[0]) for r in (await self._session.execute(SQLITE_TABLES)).all()}
        total, tid = 0, str(tenant_id)
        if "admin_users" in tables:
            for table, stmt in SQLITE_USER_DELETES:
                if table in tables:
                    total += int((await self._session.execute(stmt, {"t": tid})).rowcount or 0)
        for table, stmt in SQLITE_TENANT_DELETES:
            if table in tables:
                total += int((await self._session.execute(stmt, {"t": tid})).rowcount or 0)
        total += int((await self._session.execute(delete(M).where(M.id == tenant_id))).rowcount or 0)
        return total
