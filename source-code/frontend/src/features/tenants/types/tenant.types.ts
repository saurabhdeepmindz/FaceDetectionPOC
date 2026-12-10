/**
 * @file     src/features/tenants/types/tenant.types.ts
 * @module   Tenant administration
 * @description
 *   TenantListItem; TenantStatus.
 *   In plain words: the shapes of a tenant as the server sends it, and readers that accept only a complete, well-typed answer.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
 * @pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/src/features/tenants/types/tenant.types.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-007
 * @subtask  ST-PLT01-007-FE-14
 * @contract C-PLT01-01
 */

export const TENANT_STATUSES = ['active', 'suspended', 'offboarded'] as const;
/**
 * @class TenantStatus
 * @story US-PLT01-007
 * @subtask ST-PLT01-007-FE-14
 * In plain words: the three states of a tenant.
 */
export type TenantStatus = (typeof TENANT_STATUSES)[number];

export const DELIVERY_TYPES = ['cloud_hosted', 'on_premise'] as const;
export type DeliveryType = (typeof DELIVERY_TYPES)[number];

/**
 * @class TenantListItem
 * @story US-PLT01-007
 * @subtask ST-PLT01-007-FE-14
 * In plain words: one row of the tenant list; nothing secret is in it.
 */
export interface TenantListItem {
  id: string;
  display_no: number | null;
  name: string;
  short_code: string;
  status: TenantStatus;
  delivery_type: DeliveryType;
  region: string | null;
  primary_contact: string;
  created_at: string;
}

export interface CreatedTenant extends TenantListItem {
  limits: { requests_per_minute: number; monthly_allowance: number };
  first_admin: { name: string; email: string };
  invitation_sent: boolean;
}

export interface TenantLimits {
  requests_per_minute: number;
  monthly_allowance: number;
}

/** One tenant with its two limits (null when it has none). */
export interface TenantDetail extends TenantListItem {
  limits: TenantLimits | null;
  /** When the tenant was offboarded and the day its data may be removed (suggested keep period of 12 months); absent otherwise. */
  usage_retain_until?: string;
  /** Months the usage records are kept after offboarding (12 unless the platform set another). */
  keep_months?: number;
}

export interface TenantListPage {
  items: TenantListItem[];
  total: number;
}

type Bag = Record<string, unknown>;
const isBag = (v: unknown): v is Bag => typeof v === 'object' && v !== null && !Array.isArray(v);
const isText = (v: unknown): v is string => typeof v === 'string';
const isWhole = (v: unknown): v is number => typeof v === 'number' && Number.isInteger(v);

export function isTenantStatus(v: unknown): v is TenantStatus {
  return isText(v) && (TENANT_STATUSES as readonly string[]).includes(v);
}
export function isDeliveryType(v: unknown): v is DeliveryType {
  return isText(v) && (DELIVERY_TYPES as readonly string[]).includes(v);
}

/** A list row when every listed field has the right type, otherwise null (a damaged row is dropped, not shown half-filled). */
export function readTenantListItem(v: unknown): TenantListItem | null {
  if (!isBag(v)) return null;
  const { id, display_no, name, short_code, status, delivery_type, region, primary_contact, created_at } = v;
  const ok =
    isText(id) && isText(name) && isText(short_code) && isText(primary_contact) && isText(created_at) &&
    isTenantStatus(status) && isDeliveryType(delivery_type) &&
    (display_no === null || display_no === undefined || isWhole(display_no)) &&
    (region === null || region === undefined || isText(region));
  if (!ok) return null;
  return { id, display_no: (display_no ?? null) as number | null, name, short_code, status, delivery_type, region: (region ?? null) as string | null, primary_contact, created_at };
}

/** The answer of the create call, or null when it is not complete. */
export function readCreatedTenant(v: unknown): CreatedTenant | null {
  const item = readTenantListItem(v);
  if (!item || !isBag(v) || !isBag(v.limits) || !isBag(v.first_admin) || typeof v.invitation_sent !== 'boolean') return null;
  const { requests_per_minute, monthly_allowance } = v.limits;
  const { name, email } = v.first_admin;
  if (!isWhole(requests_per_minute) || !isWhole(monthly_allowance) || !isText(name) || !isText(email)) return null;
  return { ...item, limits: { requests_per_minute, monthly_allowance }, first_admin: { name, email }, invitation_sent: v.invitation_sent };
}

/** The tenant detail, or null when the row or the limits are damaged. */
export function readTenantDetail(v: unknown): TenantDetail | null {
  const item = readTenantListItem(v);
  if (!item || !isBag(v)) return null;
  const keep = {
    ...(typeof v.usage_retain_until === 'string' && !Number.isNaN(Date.parse(v.usage_retain_until)) ? { usage_retain_until: v.usage_retain_until } : {}),
    ...(Number.isInteger(v.keep_months) ? { keep_months: v.keep_months as number } : {}),
  };
  if (v.limits === null || v.limits === undefined) return { ...item, limits: null, ...keep };
  const limits = readTenantLimits(v.limits);
  return limits ? { ...item, limits, ...keep } : null;
}

export function readTenantLimits(v: unknown): TenantLimits | null {
  if (!isBag(v) || !isWhole(v.requests_per_minute) || !isWhole(v.monthly_allowance)) return null;
  return { requests_per_minute: v.requests_per_minute, monthly_allowance: v.monthly_allowance };
}

export function readTenantListPage(v: unknown): TenantListPage | null {
  if (!isBag(v) || !Array.isArray(v.items) || !isWhole(v.total)) return null;
  const items = v.items.map(readTenantListItem);
  return items.every((i) => i !== null) ? { items: items as TenantListItem[], total: v.total } : null;
}
