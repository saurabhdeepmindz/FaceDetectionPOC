/**
 * @file     src/features/monitoring/types/accuracy.types.ts
 * @module   Accuracy and speed dashboard
 * @description
 *   The shape of the three answers of the Accuracy and Speed Dashboard. In plain words: each reader accepts only a complete, well-typed answer; anything else is a failure.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-10
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN10-001, US-TEN10-003
 * @subtask  ST-TEN10-009-FE-01
 * @contract C-TEN10-01, C-TEN10-02, C-TEN10-03, C-TEN10-04
 */

export type ParameterStatus = 'met' | 'close_to_limit' | 'not_met' | 'not_available';
export type AccuracyPanel = 'parameters' | 'threshold' | 'spoof' | 'steps';

export interface ParameterRow {
  key: string;
  name: string;
  value: number | null;
  unit: string;
  target: string;
  status: ParameterStatus;
  source: 'live' | 'measured';
}
export interface SourceLine {
  run_id: number;
  run_date: string;
  dataset: string;
  model_version: string;
  genuine_trials: number;
  impostor_trials: number;
  attack_trials: number;
  bona_fide_trials: number;
}
export interface ParametersAnswer {
  source_line: SourceLine | null;
  parameters: ParameterRow[];
  older_than_90_days: boolean;
  live_from: string;
  live_to: string;
}
export interface ThresholdPoint {
  x: number;
  far: number;
  frr: number;
}
export interface SpoofPoint {
  x: number;
  apcer: number;
  bpcer: number;
}
export interface EvaluationsAnswer {
  threshold_curve: ThresholdPoint[];
  spoof_curve: SpoofPoint[];
  chosen_threshold: number;
  source_line: SourceLine | null;
}
export interface StepRow {
  step: string;
  avg_ms: number;
}
export interface StepsAnswer {
  steps: StepRow[];
  total_ms: number;
}

const STATUSES: readonly string[] = ['met', 'close_to_limit', 'not_met', 'not_available'];
const isBag = (v: unknown): v is Record<string, unknown> => typeof v === 'object' && v !== null && !Array.isArray(v);
const isNum = (v: unknown): v is number => typeof v === 'number' && Number.isFinite(v);
const isStr = (v: unknown): v is string => typeof v === 'string';

function readSource(v: unknown): SourceLine | null | undefined {
  if (v === null) return null;
  if (!isBag(v)) return undefined;
  const { run_id, run_date, dataset, model_version, genuine_trials, impostor_trials, attack_trials, bona_fide_trials } = v;
  if (!isNum(run_id) || !isStr(run_date) || !isStr(dataset) || !isStr(model_version) || !isNum(genuine_trials) || !isNum(impostor_trials) || !isNum(attack_trials) || !isNum(bona_fide_trials)) return undefined;
  return { run_id, run_date, dataset, model_version, genuine_trials, impostor_trials, attack_trials, bona_fide_trials };
}

function readRow(v: unknown): ParameterRow | null {
  if (!isBag(v)) return null;
  const { key, name, value, unit, target, status, source } = v;
  if (!isStr(key) || !isStr(name) || !(value === null || isNum(value)) || !isStr(unit) || !isStr(target) || !isStr(status) || !STATUSES.includes(status) || (source !== 'live' && source !== 'measured')) return null;
  return { key, name, value, unit, target, status: status as ParameterStatus, source };
}

/** The parameter table answer, or null when it is not exactly that shape. */
export function readParameters(body: unknown): ParametersAnswer | null {
  if (!isBag(body) || !Array.isArray(body.parameters) || typeof body.older_than_90_days !== 'boolean' || !isStr(body.live_from) || !isStr(body.live_to)) return null;
  const source = readSource(body.source_line);
  const rows = body.parameters.map(readRow);
  if (source === undefined || !rows.every((r) => r !== null)) return null;
  return { source_line: source, parameters: rows as ParameterRow[], older_than_90_days: body.older_than_90_days, live_from: body.live_from, live_to: body.live_to };
}

/** The curves answer, or null when it is not exactly that shape. */
export function readEvaluations(body: unknown): EvaluationsAnswer | null {
  if (!isBag(body) || !Array.isArray(body.threshold_curve) || !Array.isArray(body.spoof_curve) || !isNum(body.chosen_threshold)) return null;
  const source = readSource(body.source_line);
  const t = body.threshold_curve.map((p) => (isBag(p) && isNum(p.x) && isNum(p.far) && isNum(p.frr) ? { x: p.x, far: p.far, frr: p.frr } : null));
  const s = body.spoof_curve.map((p) => (isBag(p) && isNum(p.x) && isNum(p.apcer) && isNum(p.bpcer) ? { x: p.x, apcer: p.apcer, bpcer: p.bpcer } : null));
  if (source === undefined || !t.every((p) => p !== null) || !s.every((p) => p !== null)) return null;
  return { threshold_curve: t as ThresholdPoint[], spoof_curve: s as SpoofPoint[], chosen_threshold: body.chosen_threshold, source_line: source };
}

/** The step times answer, or null when it is not exactly that shape. */
export function readSteps(body: unknown): StepsAnswer | null {
  if (!isBag(body) || !Array.isArray(body.steps) || !isNum(body.total_ms)) return null;
  const rows = body.steps.map((r) => (isBag(r) && isStr(r.step) && isNum(r.avg_ms) ? { step: r.step, avg_ms: r.avg_ms } : null));
  return rows.every((r) => r !== null) ? { steps: rows as StepRow[], total_ms: body.total_ms } : null;
}
