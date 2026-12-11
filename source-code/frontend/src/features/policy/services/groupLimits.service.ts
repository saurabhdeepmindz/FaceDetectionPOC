/**
 * @file     src/features/policy/services/groupLimits.service.ts
 * @module   Match policy
 * @description
 *   groupLimitsService: reads, saves and resets the gate limits of a group.
 *   In plain words: the tenant is never sent, the session decides it; a changed request carries the console header; a refusal becomes a plain kind.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-API-04
 * @pseudo-source none (R125)
 * @lld-synced v0.1
 * @status   built
 * @story    US-API04-003, US-API04-004
 * @subtask  ST-API04-004-FE-01
 * @contract C-API04-03, C-API04-04
 */
import { CONSOLE_HEADER } from '../../../lib/api-client';

export interface LimitsTransport {
  (path: string, init: { method: 'GET' | 'PUT' | 'DELETE'; body?: unknown }): Promise<{ status: number; body: unknown }>;
}

/** Same site, cookies included, the console header on for a change; status 0 means the server was not reached. */
export const fetchTransport: LimitsTransport = async (path, init) => {
  const headers: Record<string, string> = { Accept: 'application/json' };
  if (init.method !== 'GET') headers[CONSOLE_HEADER] = '1';
  if (init.body !== undefined) headers['Content-Type'] = 'application/json';
  try {
    const response = await fetch(path, { method: init.method, credentials: 'include', headers, body: init.body === undefined ? undefined : JSON.stringify(init.body), cache: 'no-store' });
    return { status: response.status, body: await response.json().catch(() => undefined) };
  } catch {
    return { status: 0, body: undefined };
  }
};

export const GROUP_LIMITS_API = '/admin/v1/policy/groups';
export const LIMIT_NAMES = ['min_height_pct', 'min_height_px', 'max_centre_offset_pct', 'max_yaw', 'max_pitch', 'max_roll', 'dominance_ratio', 'min_confidence'] as const;
export type LimitName = (typeof LIMIT_NAMES)[number];
export type Limits = Partial<Record<LimitName, number>>;
const GROUP = /^[A-Za-z0-9_-]{1,64}$/;

export interface GroupLimits {
  group_id: string;
  limits: Limits;
  updated_by: string;
  updated_at: string;
}
export interface GroupLimitsView {
  groups: GroupLimits[];
  standard: Record<LimitName, number>;
  ranges: Record<LimitName, { min: number; max: number }>;
}

export type GroupLimitsFailure = { kind: 'invalid' } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'unknown' } | { kind: 'failed' };
export type GroupLimitsReadResult = { kind: 'ok'; view: GroupLimitsView } | GroupLimitsFailure;
export type GroupLimitsActionResult = { kind: 'ok' } | GroupLimitsFailure;

const isObject = (v: unknown): v is Record<string, unknown> => typeof v === 'object' && v !== null;
const isNumberMap = (v: unknown): v is Record<string, number> => isObject(v) && Object.values(v).every((n) => typeof n === 'number' && Number.isFinite(n));

function readView(body: unknown): GroupLimitsView | null {
  if (!isObject(body) || !Array.isArray(body.groups) || !isNumberMap(body.standard) || !isObject(body.ranges)) return null;
  const ranges = body.ranges as Record<string, { min: unknown; max: unknown }>;
  for (const name of LIMIT_NAMES) {
    if (typeof body.standard[name] !== 'number' || !isObject(ranges[name]) || typeof ranges[name].min !== 'number' || typeof ranges[name].max !== 'number') return null;
  }
  const groups = body.groups.filter((g): g is Record<string, unknown> => isObject(g) && typeof g.group_id === 'string' && GROUP.test(g.group_id) && isNumberMap(g.limits)).map((g) => ({
    group_id: g.group_id as string,
    limits: g.limits as Limits,
    updated_by: typeof g.updated_by === 'string' ? g.updated_by : '',
    updated_at: typeof g.updated_at === 'string' ? g.updated_at : '',
  }));
  return { groups, standard: body.standard as Record<LimitName, number>, ranges: ranges as GroupLimitsView['ranges'] };
}

function failure(status: number): GroupLimitsFailure {
  if (status === 401) return { kind: 'session_ended' };
  if (status === 403) return { kind: 'forbidden' };
  if (status === 400 || status === 422) return { kind: 'invalid' };
  if (status === 404) return { kind: 'unknown' };
  return { kind: 'failed' };
}

/**
 * @class GroupLimitsService
 * @story US-API04-003, US-API04-004
 * @subtask ST-API04-004-FE-01
 * @contract C-API04-03, C-API04-04
 * @owasp A01 A03
 * In plain words: `read`, `save` and `reset`; a group id that is not letters, digits, underscore or dash, or a value that is not a finite number, is refused without a call.
 */
export class GroupLimitsService {
  constructor(private readonly transport: LimitsTransport = fetchTransport) {}

  async read(): Promise<GroupLimitsReadResult> {
    const answer = await this.transport(GROUP_LIMITS_API, { method: 'GET' });
    if (answer.status !== 200) return failure(answer.status);
    const view = readView(answer.body);
    return view ? { kind: 'ok', view } : { kind: 'failed' };
  }

  async save(groupId: string, limits: Limits): Promise<GroupLimitsActionResult> {
    const entries = Object.entries(limits);
    if (!GROUP.test(groupId) || entries.length === 0 || entries.some(([k, v]) => !(LIMIT_NAMES as readonly string[]).includes(k) || typeof v !== 'number' || !Number.isFinite(v))) return { kind: 'invalid' };
    const answer = await this.transport(`${GROUP_LIMITS_API}/${groupId}`, { method: 'PUT', body: { limits } });
    return answer.status === 200 ? { kind: 'ok' } : failure(answer.status);
  }

  async reset(groupId: string): Promise<GroupLimitsActionResult> {
    if (!GROUP.test(groupId)) return { kind: 'invalid' };
    const answer = await this.transport(`${GROUP_LIMITS_API}/${groupId}`, { method: 'DELETE' });
    return answer.status === 204 ? { kind: 'ok' } : failure(answer.status);
  }
}

export const groupLimitsService = new GroupLimitsService();
