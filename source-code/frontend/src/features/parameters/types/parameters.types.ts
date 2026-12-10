/**
 * @file     src/features/parameters/types/parameters.types.ts
 * @module   Tenant parameters
 * @description
 *   The shapes the server sends for parameters and requests.
 *   In plain words: each reader returns the typed answer or null when anything is missing or of the wrong kind, so a page never shows a half-read answer.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-003, US-PLT05-004, US-PLT05-006
 * @subtask  ST-PLT05-003-FE-01
 * @contract C-PLT05-03, C-PLT05-04
 */

export const STATES = ['waiting', 'approved', 'rejected', 'withdrawn', 'expired'] as const;
export type RequestState = (typeof STATES)[number];

export interface RequestView {
  id: number;
  key: string;
  old_value: number;
  new_value: number;
  reason: string;
  state: RequestState;
  origin: 'tenant' | 'platform';
  requested_by: string | null;
  requested_at: string;
  decided_by: string | null;
  decided_at: string | null;
  decision_note: string | null;
  tenant_id?: string;
  tenant?: string;
  days_waiting?: number | null;
}

export interface ParameterItem {
  key: string;
  name: string;
  unit: string;
  default: number;
  min: number;
  max: number;
  safe: 'down' | 'up' | null;
  value: number;
  source: 'default' | 'approved';
  waiting: RequestView | null;
  last_decision: RequestView | null;
}

export interface ParametersAnswer {
  items: ParameterItem[];
  read_only: boolean;
  notices: RequestView[];
}

export interface TenantParametersAnswer {
  tenant_id: string;
  tenant: string;
  items: ParameterItem[];
  read_only: boolean;
}

export interface RequestsAnswer {
  items: RequestView[];
  next_before: number | null;
  read_only: boolean;
}

export interface HistoryFilter {
  from?: string;
  to?: string;
  key?: string;
  tenant?: string;
}

const bag = (v: unknown): Record<string, unknown> => (typeof v === 'object' && v !== null && !Array.isArray(v) ? (v as Record<string, unknown>) : {});
const num = (v: unknown): v is number => typeof v === 'number' && Number.isFinite(v);
const text = (v: unknown): v is string => typeof v === 'string';
const orNull = (v: unknown): string | null => (text(v) ? v : null);

export function readRequest(raw: unknown): RequestView | null {
  const b = bag(raw);
  if (!num(b.id) || !text(b.key) || !num(b.old_value) || !num(b.new_value) || !text(b.reason) || !text(b.requested_at)) return null;
  if (!(STATES as readonly unknown[]).includes(b.state) || (b.origin !== 'tenant' && b.origin !== 'platform')) return null;
  return {
    id: b.id,
    key: b.key,
    old_value: b.old_value,
    new_value: b.new_value,
    reason: b.reason,
    state: b.state as RequestState,
    origin: b.origin,
    requested_by: orNull(b.requested_by),
    requested_at: b.requested_at,
    decided_by: orNull(b.decided_by),
    decided_at: orNull(b.decided_at),
    decision_note: orNull(b.decision_note),
    tenant_id: text(b.tenant_id) ? b.tenant_id : undefined,
    tenant: text(b.tenant) ? b.tenant : undefined,
    days_waiting: num(b.days_waiting) ? b.days_waiting : null,
  };
}

function readItem(raw: unknown): ParameterItem | null {
  const b = bag(raw);
  if (!text(b.key) || !text(b.name) || !text(b.unit) || !num(b.default) || !num(b.min) || !num(b.max) || !num(b.value)) return null;
  const waiting = b.waiting === null || b.waiting === undefined ? null : readRequest(b.waiting);
  const last = b.last_decision === null || b.last_decision === undefined ? null : readRequest(b.last_decision);
  if ((b.waiting && !waiting) || (b.last_decision && !last)) return null;
  return {
    key: b.key,
    name: b.name,
    unit: b.unit,
    default: b.default,
    min: b.min,
    max: b.max,
    safe: b.safe === 'down' || b.safe === 'up' ? b.safe : null,
    value: b.value,
    source: b.source === 'approved' ? 'approved' : 'default',
    waiting,
    last_decision: last,
  };
}

export function readParameters(body: unknown): ParametersAnswer | null {
  const b = bag(body);
  if (!Array.isArray(b.items) || typeof b.read_only !== 'boolean') return null;
  const items = b.items.map(readItem);
  if (!items.every((i): i is ParameterItem => i !== null)) return null;
  const notices = Array.isArray(b.notices) ? b.notices.map(readRequest).filter((n): n is RequestView => n !== null) : [];
  return { items, read_only: b.read_only, notices };
}

export function readRequests(body: unknown): RequestsAnswer | null {
  const b = bag(body);
  if (!Array.isArray(b.items)) return null;
  const items = b.items.map(readRequest);
  if (!items.every((i): i is RequestView => i !== null)) return null;
  return { items, next_before: num(b.next_before) ? b.next_before : null, read_only: b.read_only === true };
}

export function readTenantParameters(body: unknown): TenantParametersAnswer | null {
  const b = bag(body);
  const list = readParameters(body);
  if (!list || !text(b.tenant_id) || !text(b.tenant)) return null;
  return { tenant_id: b.tenant_id, tenant: b.tenant, items: list.items, read_only: list.read_only };
}
