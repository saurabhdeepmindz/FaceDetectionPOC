/**
 * @file     src/features/monitoring/constants/accuracy.constants.ts
 * @module   Accuracy and speed dashboard
 * @description
 *   The words of the Accuracy and Speed Dashboard. In plain words: every label, status word and message in one place.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-10
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN10-009, US-TEN10-012
 * @subtask  ST-TEN10-009-FE-04
 * @contract C-TEN10-01, C-TEN10-02, C-TEN10-03, C-TEN10-04
 */
import type { ParameterStatus } from '../types/accuracy.types';

export const ACCURACY_PATH = '/accuracy';

export const ACCURACY_TEXT = {
  title: 'Accuracy and Speed Dashboard',
  intro: 'Are we within the targets?',
  viewer: 'You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9).',
  loading: 'Loading the accuracy and speed figures\u2026',
  retry: 'Try again',
  loadFailed: 'The figures could not be loaded. Try again in a moment.',
  forbidden: 'This page is for your organisation. Platform people see the Platform Overview.',
  graph: 'Graph',
  table: 'Table',
  export: 'Export CSV',
  exporting: 'Exporting\u2026',
  exported: 'The CSV was downloaded.',
  exportErrors: {
    rate_limited: 'Too many exports in a minute. Wait a moment and try again.',
    forbidden: 'You cannot export this page.',
    failed: 'The export failed. Try again in a moment.',
  } as Record<string, string>,
  source: (date: string, dataset: string, model: string): string => `Accuracy figures: evaluation run of ${date}, ${dataset}, model ${model}. Speed figures are live (last 7 days). Measured every quarter and after any model change.`,
  noRunTitle: 'No evaluation run yet',
  noRunHelp: 'ABC supplies the pictures of about 200 employees before go-live; the accuracy figures appear after the first evaluation run. The speed figures below are live.',
  oldRun: (date: string): string => `The last evaluation is older than 90 days (run of ${date}). Ask for a new evaluation run.`,
  parametersTitle: 'Parameters against targets',
  parametersColumns: ['Parameter', 'Value', 'Target', 'Status'],
  thresholdTitle: 'Threshold curve',
  thresholdHelp: 'FAR and FRR against the match threshold.',
  thresholdChosen: (v: number): string => `chosen threshold ${v}`,
  spoofTitle: 'Spoof-check errors',
  spoofHelp: 'APCER and BPCER against the live-person score.',
  stepsTitle: 'Speed by step',
  stepsHelp: 'Average time of each step of a check, with the total.',
  stepsColumns: ['Step', 'Average ms'],
  stepsTotal: 'Total',
  noCurve: 'No curve yet. It appears with the first evaluation run.',
  noSteps: 'No checks in the last 7 days.',
  thresholdColumns: ['Threshold', 'FAR %', 'FRR %'],
  spoofColumns: ['Live-person score', 'APCER %', 'BPCER %'],
  status: { met: 'Met', close_to_limit: 'Close to the limit', not_met: 'Not met', not_available: 'Not available' } as Record<ParameterStatus, string>,
  shape: { met: '\u25CF', close_to_limit: '\u25B2', not_met: '\u25A0', not_available: '\u25CB' } as Record<ParameterStatus, string>,
  value: (v: number | null, unit: string): string => (v === null ? '\u2014' : `${v.toLocaleString('en-US', { maximumFractionDigits: 3 })} ${unit}`),
  ms: (v: number): string => `${v.toLocaleString('en-US', { maximumFractionDigits: 1 })} ms`,
} as const;
