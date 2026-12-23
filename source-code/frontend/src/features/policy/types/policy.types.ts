/**
 * @file     src/features/policy/types/policy.types.ts
 * @module   Match policy
 * @description
 *   Policy types and the reader of the server's answer.
 *   In plain words: the values and the ranges are the server's own; an answer that is not of the expected shape is refused.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-06
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN06-001, US-TEN06-002
 * @subtask  ST-TEN06-001-FE-01
 * @contract C-TEN06-01, C-TEN06-02
 */

/** The catalogue key of each field; the two thresholds are kept in hundredths by the server. */
export const PARAMETER_KEY: Record<PolicyField, { key: string; scale: number }> = {
  match_threshold: { key: 'match_threshold_pct', scale: 100 },
  min_face_px: { key: 'min_face_px', scale: 1 },
  max_head_angle_deg: { key: 'max_head_angle_deg', scale: 1 },
  liveness_threshold: { key: 'liveness_threshold_pct', scale: 100 },
  // R133: the five photo-quality limits are whole numbers and keep their own names.
  min_face_height_percent: { key: 'min_face_height_percent', scale: 1 },
  max_centre_offset_percent: { key: 'max_centre_offset_percent', scale: 1 },
  max_yaw_deg: { key: 'max_yaw_deg', scale: 1 },
  max_pitch_deg: { key: 'max_pitch_deg', scale: 1 },
  max_roll_deg: { key: 'max_roll_deg', scale: 1 },
};

export const FIELDS = ['match_threshold', 'min_face_px', 'max_head_angle_deg', 'liveness_threshold', 'min_face_height_percent', 'max_centre_offset_percent', 'max_yaw_deg', 'max_pitch_deg', 'max_roll_deg'] as const;
/** The five photo-quality limits (R133); the first four fields are the match and live-person values. */
export const PHOTO_FIELDS = ['min_face_height_percent', 'max_centre_offset_percent', 'max_yaw_deg', 'max_pitch_deg', 'max_roll_deg'] as const;
/** The fields that must be whole numbers. */
export const WHOLE_FIELDS: ReadonlySet<string> = new Set(['min_face_px', 'max_head_angle_deg', ...PHOTO_FIELDS]);
export type PolicyField = (typeof FIELDS)[number];
export type PolicyValues = Record<PolicyField, number>;
export type PolicyRanges = Record<PolicyField, { min: number; max: number }>;

export interface PolicyView {
  policy: PolicyValues;
  defaults: PolicyValues;
  ranges: PolicyRanges;
  is_default: boolean;
  last_change: { by: string; at: string } | null;
  changed?: string[];
  /** Changes asked for and not yet decided, by field (the value is in the units of the page). */
  waiting?: Partial<Record<PolicyField, { id: number; value: number }>>;
}

const bag = (v: unknown): Record<string, unknown> => (typeof v === 'object' && v !== null && !Array.isArray(v) ? (v as Record<string, unknown>) : {});
const num = (v: unknown): v is number => typeof v === 'number' && Number.isFinite(v);

function readValues(raw: unknown): PolicyValues | null {
  const b = bag(raw);
  if (!FIELDS.every((f) => num(b[f]))) return null;
  return Object.fromEntries(FIELDS.map((f) => [f, b[f] as number])) as PolicyValues;
}

/** The policy answer of the server, or null when anything is missing or of the wrong kind. */
export function readPolicy(body: unknown): PolicyView | null {
  const b = bag(body);
  const policy = readValues(b.policy);
  const defaults = readValues(b.defaults);
  const rangesBag = bag(b.ranges);
  if (!policy || !defaults || typeof b.is_default !== 'boolean') return null;
  const ranges = {} as PolicyRanges;
  for (const f of FIELDS) {
    const r = bag(rangesBag[f]);
    if (!num(r.min) || !num(r.max) || r.min > r.max) return null;
    ranges[f] = { min: r.min, max: r.max };
  }
  let last: PolicyView['last_change'] = null;
  if (b.last_change !== null && b.last_change !== undefined) {
    const l = bag(b.last_change);
    if (typeof l.by !== 'string' || typeof l.at !== 'string') return null;
    last = { by: l.by, at: l.at };
  }
  const changed = Array.isArray(b.changed) && b.changed.every((c) => typeof c === 'string') ? (b.changed as string[]) : undefined;
  return { policy, defaults, ranges, is_default: b.is_default, last_change: last, changed };
}
