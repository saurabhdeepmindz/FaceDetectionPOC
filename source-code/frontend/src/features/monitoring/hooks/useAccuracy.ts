/**
 * @file     src/features/monitoring/hooks/useAccuracy.ts
 * @module   Accuracy and speed dashboard
 * @description
 *   The state of the Accuracy and Speed Dashboard. In plain words: the three reads together, one export at a time, a note for the panel that was exported.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-10
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN10-009, US-TEN10-012, US-TEN10-014
 * @subtask  ST-TEN10-009-FE-03
 * @contract C-TEN10-01, C-TEN10-02, C-TEN10-03, C-TEN10-04
 */
import { useCallback, useEffect, useRef, useState } from 'react';

import { accuracyService } from '../services/accuracy.service';
import type { AccuracyService } from '../services/accuracy.service';
import type { AccuracyPanel, EvaluationsAnswer, ParametersAnswer, StepsAnswer } from '../types/accuracy.types';

export type AccuracyState =
  | { kind: 'loading' }
  | { kind: 'ready'; parameters: ParametersAnswer; evaluations: EvaluationsAnswer; steps: StepsAnswer }
  | { kind: 'forbidden' }
  | { kind: 'session_ended' }
  | { kind: 'failed' };
export type AccuracyNote = { kind: 'busy' | 'ok'; panel: AccuracyPanel } | { kind: 'error'; panel: AccuracyPanel; error: string };

type Service = Pick<AccuracyService, 'parameters' | 'evaluations' | 'steps' | 'exportCsv'>;

/**
 * @class useAccuracy
 * @story US-TEN10-009, US-TEN10-012, US-TEN10-014
 * @subtask ST-TEN10-009-FE-03
 * @contract C-TEN10-01, C-TEN10-02, C-TEN10-03, C-TEN10-04
 * @owasp A01
 * In plain words: `refresh` reads the three answers again; `exportPanel` hands the CSV of one panel to `save`.
 */
export function useAccuracy(save: (text: string, filename: string) => void, service: Service = accuracyService) {
  const [state, setState] = useState<AccuracyState>({ kind: 'loading' });
  const [note, setNote] = useState<AccuracyNote | null>(null);
  const [attempt, setAttempt] = useState(0);
  const busy = useRef(false);

  useEffect(() => {
    let live = true;
    setState({ kind: 'loading' });
    Promise.all([service.parameters(), service.evaluations(), service.steps()])
      .then(([a, b, c]) => {
        if (!live) return;
        if (a.kind === 'ok' && b.kind === 'ok' && c.kind === 'ok') setState({ kind: 'ready', parameters: a.data, evaluations: b.data, steps: c.data });
        else {
          const bad = [a, b, c].find((r) => r.kind !== 'ok');
          setState({ kind: bad?.kind === 'forbidden' || bad?.kind === 'session_ended' ? bad.kind : 'failed' });
        }
      })
      .catch(() => {
        if (live) setState({ kind: 'failed' });
      });
    return () => {
      live = false;
    };
  }, [service, attempt]);

  const refresh = useCallback(() => {
    setNote(null);
    setAttempt((n) => n + 1);
  }, []);

  const exportPanel = useCallback(
    async (panel: AccuracyPanel): Promise<void> => {
      if (busy.current || state.kind !== 'ready') return;
      busy.current = true;
      setNote({ kind: 'busy', panel });
      try {
        const r = await service.exportCsv(panel);
        if (r.kind === 'ok') {
          save(r.text, r.filename);
          setNote({ kind: 'ok', panel });
        } else if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
        else setNote({ kind: 'error', panel, error: r.kind });
      } catch {
        setNote({ kind: 'error', panel, error: 'failed' });
      } finally {
        busy.current = false;
      }
    },
    [service, state.kind, save],
  );

  return { state, note, refresh, exportPanel };
}
