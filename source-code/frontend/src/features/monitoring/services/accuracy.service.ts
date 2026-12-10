/**
 * @file     src/features/monitoring/services/accuracy.service.ts
 * @module   Accuracy and speed dashboard
 * @description
 *   The calls of the Accuracy and Speed Dashboard. In plain words: three reads and the CSV of a panel; nothing is written, no tenant is sent.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-10
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN10-001, US-TEN10-003, US-TEN10-004
 * @subtask  ST-TEN10-009-FE-02
 * @contract C-TEN10-01, C-TEN10-02, C-TEN10-03, C-TEN10-04
 */
import { readEvaluations, readParameters, readSteps } from '../types/accuracy.types';
import type { AccuracyPanel, EvaluationsAnswer, ParametersAnswer, StepsAnswer } from '../types/accuracy.types';
import { fetchTransport } from './kpis.service';
import type { KpisTransport } from './kpis.service';

export const ACCURACY_API = '/admin/v1/kpis';
const PANELS: readonly AccuracyPanel[] = ['parameters', 'threshold', 'spoof', 'steps'];

type Refusal = { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'rate_limited' } | { kind: 'failed' };
export type ParametersResult = { kind: 'ok'; data: ParametersAnswer } | Refusal;
export type EvaluationsResult = { kind: 'ok'; data: EvaluationsAnswer } | Refusal;
export type StepsResult = { kind: 'ok'; data: StepsAnswer } | Refusal;
export type AccuracyExportResult = { kind: 'ok'; text: string; filename: string } | Refusal;

function refusal(status: number): Refusal {
  switch (status) {
    case 401:
      return { kind: 'session_ended' };
    case 403:
      return { kind: 'forbidden' };
    case 429:
      return { kind: 'rate_limited' };
    default:
      return { kind: 'failed' };
  }
}

/**
 * @class AccuracyService
 * @story US-TEN10-001, US-TEN10-003, US-TEN10-004
 * @subtask ST-TEN10-009-FE-02
 * @contract C-TEN10-01, C-TEN10-02, C-TEN10-03, C-TEN10-04
 * @owasp A01 A03
 * In plain words: `parameters`, `evaluations`, `steps` and `exportCsv(panel)`; a panel name that is not one of the four is refused before any call.
 */
export class AccuracyService {
  constructor(private readonly transport: KpisTransport = fetchTransport) {}

  async parameters(): Promise<ParametersResult> {
    const answer = await this.transport(`${ACCURACY_API}/parameters`, 'json');
    const data = answer.status === 200 ? readParameters(answer.body) : null;
    return data ? { kind: 'ok', data } : answer.status === 200 ? { kind: 'failed' } : refusal(answer.status);
  }

  async evaluations(): Promise<EvaluationsResult> {
    const answer = await this.transport(`${ACCURACY_API}/evaluations`, 'json');
    const data = answer.status === 200 ? readEvaluations(answer.body) : null;
    return data ? { kind: 'ok', data } : answer.status === 200 ? { kind: 'failed' } : refusal(answer.status);
  }

  async steps(): Promise<StepsResult> {
    const answer = await this.transport(`${ACCURACY_API}/steps`, 'json');
    const data = answer.status === 200 ? readSteps(answer.body) : null;
    return data ? { kind: 'ok', data } : answer.status === 200 ? { kind: 'failed' } : refusal(answer.status);
  }

  async exportCsv(panel: AccuracyPanel): Promise<AccuracyExportResult> {
    if (!PANELS.includes(panel)) return { kind: 'failed' };
    const answer = await this.transport(`${ACCURACY_API}/export?panel=${panel}`, 'csv');
    if (answer.status !== 200) return refusal(answer.status);
    const body = typeof answer.body === 'string' ? answer.body.replace(/^\uFEFF/, '') : '';
    return body === '' ? { kind: 'failed' } : { kind: 'ok', text: `\uFEFF${body}`, filename: `accuracy-${panel}.csv` };
  }
}

export const accuracyService = new AccuracyService();
